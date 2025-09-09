import java.util.LinkedHashMap;
import java.util.Map;

public class MapExample {
    public static void main(String[] args){
        Map<String, String> map = new LinkedHashMap<>();
        map.put("101", "Ram");
        map.put("102", "Sita");
        map.put("103", "sanjana");
        map.put("104", "Avinash");
        System.out.println(map);
    }
}
