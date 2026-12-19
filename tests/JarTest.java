import java.util.jar.*;
public class JarTest{
 public static void main(String[] args)throws Exception{
  try(var f=new JarFile(args[0],true)){
   for(var e:f.stream().toList()){
    f.getInputStream(e).readAllBytes();
    if(!e.getName().startsWith("META-INF/")&&e.getCodeSigners()==null)throw new Error(e.getName());
   }
   System.out.println("JAR v1 verification OK");
  }
 }
}
