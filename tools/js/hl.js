var HKW={};('alignas|alignof|auto|bool|break|case|catch|char|class|const|constexpr|continue|'+
 'decltype|default|delete|do|double|else|enum|explicit|export|extern|false|float|for|friend|'+
 'goto|if|inline|int|long|mutable|namespace|new|noexcept|nullptr|operator|private|protected|'+
 'public|register|return|short|signed|sizeof|static|static_cast|struct|switch|template|this|'+
 'throw|true|try|typedef|typename|union|unsigned|using|virtual|void|volatile|while|'+
 'string|vector|size_t|map|set|pair').split('|').forEach(function(k){HKW[k]=1;});
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function hl(src,ids){
  var out='',i=0,m;
  while(i<src.length){
    var rest=src.slice(i);
    if((m=rest.match(/^\/\/[^\n]*/))) out+='<span class="com">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^#[a-z]+/))) out+='<span class="pp">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^"(?:\\.|[^"\\])*"/))||(m=rest.match(/^'(?:\\.|[^'\\])*'/)))
      out+='<span class="str">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^\d[\w.]*/))) out+='<span class="num">'+esc(m[0])+'</span>';
    else if((m=rest.match(/^[A-Za-z_]\w*/)))
      out+=HKW[m[0]]?'<span class="kw">'+m[0]+'</span>':(ids?'<span class="id">'+m[0]+'</span>':m[0]);
    else{out+=esc(src[i]);i++;continue;}
    i+=m[0].length;
  }
  return out;
}
