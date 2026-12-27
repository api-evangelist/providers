---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: A10 Networks Agentic Access
  operation_count: 19
  slug: a10-networks-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- description: The Thunder Kubernetes Connector (TKC) runs inside Kubernetes and configures upstream Thunder ADC objects automatically as pods are created and scaled. It defines 24 CRDs covering VirtualServer, Virtu
  name: A10 Thunder Kubernetes Connector (TKC)
  slug: thunder-kubernetes-connector
- baseURL_template: https://{thunder-host}
  baseurl_source: spec_template
  description: Session sign-on and sign-off
  name: A10 Networks Authentication API
  slug: a10-networks-authentication-api
- baseURL_template: https://{thunder-host}
  baseurl_source: spec_template
  description: Active health probes attached to servers and service groups
  name: A10 Networks SLB Health Monitor API
  slug: a10-networks-slb-health-monitor-api
- baseURL_template: https://{thunder-host}
  baseurl_source: spec_template
  description: Real backend servers
  name: A10 Networks SLB Server API
  slug: a10-networks-slb-server-api
- baseURL_template: https://{thunder-host}
  baseurl_source: spec_template
  description: Service groups (pools) that bind real servers to a load-balancing method
  name: A10 Networks SLB Service Group API
  slug: a10-networks-slb-service-group-api
- baseURL_template: https://{thunder-host}
  baseurl_source: spec_template
  description: Virtual servers (VIPs) that front pools of real servers
  name: A10 Networks SLB Virtual Server API
  slug: a10-networks-slb-virtual-server-api
artifact_total: 29
collections:
- collection_type: open
  name: A10 Networks ACOS aXAPI v3 Authentication API
  slug: open-a10-networks-authentication-api
- collection_type: open
  name: A10 Networks ACOS aXAPI v3 SLB Health Monitor API
  slug: open-a10-networks-slb-health-monitor-api
- collection_type: open
  name: A10 Networks ACOS aXAPI v3 SLB Server API
  slug: open-a10-networks-slb-server-api
- collection_type: open
  name: A10 Networks ACOS aXAPI v3 SLB Service Group API
  slug: open-a10-networks-slb-service-group-api
- collection_type: open
  name: A10 Networks ACOS aXAPI v3 SLB Virtual Server API
  slug: open-a10-networks-slb-virtual-server-api
common:
- group: agent
  href: https://artifacts.apis.io/a10-networks/agentic-access/a10-networks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/a10-networks-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/rules/a10-networks-rules.yml
  title: ''
  type: Spectral
  url: rules/a10-networks-rules.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/rules/a10-networks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/a10-networks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/vocabulary/a10-networks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a10-networks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a10-networks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/data-model/a10-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a10-networks-data-model.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/errors/a10-networks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a10-networks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a10-networks/conformance/a10-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a10-networks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a10-networks/llms/a10-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a10-networks-llms.txt
- group: other
  href: https://artifacts.apis.io/a10-networks/hosts/a10-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a10-networks-hosts.yml
- group: build
  href: https://artifacts.apis.io/a10-networks/integrations/a10-networks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/a10-networks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a10-networks/vendors/a10-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a10-networks-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.a10networks.com/solutions/security/
- group: other
  title: ''
  type: Leadership
  url: https://www.a10networks.com/company/leadership/
- group: auth
  href: https://artifacts.apis.io/a10-networks/authentication/a10-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a10-networks-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/a10-networks/plans/a10-networks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a10-networks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/a10-networks/rate-limits/a10-networks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a10-networks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/a10-networks/finops/a10-networks-finops.yml
  title: ''
  type: FinOps
  url: finops/a10-networks-finops.yml
- group: other
  href: https://artifacts.apis.io/a10-networks/capabilities/a10-networks-capability-edges.yml
  title: A10 Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/a10-networks-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/a10-networks/security/a10-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a10-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.a10networks.com
- group: other
  title: ''
  type: Products
  url: https://www.a10networks.com/products/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.a10networks.com
- group: docs
  title: ''
  type: aXAPI Documentation
  url: https://documentation.a10networks.com/ACOS-Docs/axapi/702/start_here.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/a10networks
- group: other
  title: ''
  type: TerraformProvider
  url: https://github.com/a10networks/terraform-provider-thunder
- group: build
  title: ''
  type: AnsibleCollection
  url: https://github.com/a10networks/a10-acos-axapi
- group: build
  title: ''
  type: PythonClient
  url: https://github.com/a10networks/acos-client
- group: other
  title: ''
  type: KubernetesConnector
  url: https://github.com/a10networks/tkc-doc
- group: operate
  title: ''
  type: OpenStackOctavia
  url: https://github.com/a10networks/a10-octavia
- group: other
  title: ''
  type: PrometheusExporter
  url: https://github.com/a10networks/PrometheusExporter
- group: other
  title: ''
  type: AWSCloudFormation
  url: https://github.com/a10networks/AWS-CFT
- group: other
  title: ''
  type: AzureARMTemplates
  url: https://github.com/a10networks/A10-azure-arm-templates
- group: other
  title: ''
  type: VMwareTemplates
  url: https://github.com/a10networks/a10-vmware-templates
- group: other
  title: ''
  type: aFleXScripts
  url: https://github.com/a10networks/aflex-collection
- group: other
  title: ''
  type: HelmChart
  url: https://github.com/a10networks/acos-prometheus-exporter-helm-chart
- group: operate
  title: ''
  type: Support
  url: https://support.a10networks.com
- group: operate
  title: ''
  type: Community
  url: https://glm.a10networks.com
- group: company
  title: ''
  type: Blog
  url: https://www.a10networks.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.a10networks.com/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.a10networks.com
- group: company
  title: ''
  type: Careers
  url: https://www.a10networks.com/company/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.a10networks.com/contact-us/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/A10Networks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/a10networks
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/a10networks
- group: build
  title: ''
  type: GitHub
  url: https://github.com/a10networks
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.a10networks.com/ACOS-Docs/axapi/702/start_here.html
coverage:
  checked: '2026-12-06'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found on the provider's developer site.
  evidence:
  - status: 0
    url: https://developer.a10networks.com
  reason: no-machine-readable-spec
  state: unreadable
crds:
- name: A10IPPool
  url: https://artifacts.apis.io/a10-networks/crd/A10IPPool.yaml
- name: AccessListExtended
  url: https://artifacts.apis.io/a10-networks/crd/AccessListExtended.yaml
- name: AccessListStandard
  url: https://artifacts.apis.io/a10-networks/crd/AccessListStandard.yaml
- name: ActiveActiveHADevice
  url: https://artifacts.apis.io/a10-networks/crd/ActiveActiveHADevice.yaml
- name: ClientSsl
  url: https://artifacts.apis.io/a10-networks/crd/ClientSsl.yaml
- name: DeploymentConfig
  url: https://artifacts.apis.io/a10-networks/crd/DeploymentConfig.yaml
- name: HealthMonitor
  url: https://artifacts.apis.io/a10-networks/crd/HealthMonitor.yaml
- name: NatPool
  url: https://artifacts.apis.io/a10-networks/crd/NatPool.yaml
- name: ServerSsl
  url: https://artifacts.apis.io/a10-networks/crd/ServerSsl.yaml
- name: ServiceGroup
  url: https://artifacts.apis.io/a10-networks/crd/ServiceGroup.yaml
- name: TemplateCipher
  url: https://artifacts.apis.io/a10-networks/crd/TemplateCipher.yaml
- name: TemplateExternalService
  url: https://artifacts.apis.io/a10-networks/crd/TemplateExternalService.yaml
- name: TemplateHttp
  url: https://artifacts.apis.io/a10-networks/crd/TemplateHttp.yaml
- name: TemplateHttpPolicy
  url: https://artifacts.apis.io/a10-networks/crd/TemplateHttpPolicy.yaml
- name: TemplatePersistSourceIp
  url: https://artifacts.apis.io/a10-networks/crd/TemplatePersistSourceIp.yaml
- name: TemplatePolicy
  url: https://artifacts.apis.io/a10-networks/crd/TemplatePolicy.yaml
- name: TemplatePort
  url: https://artifacts.apis.io/a10-networks/crd/TemplatePort.yaml
- name: TemplateSlbServer
  url: https://artifacts.apis.io/a10-networks/crd/TemplateSlbServer.yaml
- name: TemplateTcp
  url: https://artifacts.apis.io/a10-networks/crd/TemplateTcp.yaml
- name: TemplateTcpProxy
  url: https://artifacts.apis.io/a10-networks/crd/TemplateTcpProxy.yaml
- name: TemplateUdp
  url: https://artifacts.apis.io/a10-networks/crd/TemplateUdp.yaml
- name: TemplateVirtualPort
  url: https://artifacts.apis.io/a10-networks/crd/TemplateVirtualPort.yaml
- name: VirtualPort
  url: https://artifacts.apis.io/a10-networks/crd/VirtualPort.yaml
- name: VirtualServer
  url: https://artifacts.apis.io/a10-networks/crd/VirtualServer.yaml
- name: a10 crd installation
  url: https://artifacts.apis.io/a10-networks/crd/a10-crd-installation.yaml
created: '2026-05-25'
description: 'A10 Networks (NYSE: ATEN) is a San Jose, California–headquartered application delivery and cybersecurity company founded in 2004 by Lee Chen. A10 builds the ACOS (Application Centric Operating System) software platform that powers its Thunder family of physical appliances, virtual machines (vThunder), and containerized form factors across hyperscalers and private clouds. The product line spans the Thunder ADC (Application Delivery Controller for L4–L7 server load balancing and GSLB), the Thunder TPS / A10 Defend portfolio (DDoS detection, mitigation, orchestration, and Threat Control SaaS) protecting service-provider and enterprise networks from volumetric and application-layer attacks, Thunder CGN (Carrier-Grade NAT and IPv4/IPv6 transition), Thunder CFW (consolidated firewall, VPN, CGN, and secure web gateway), SSL Insight for encrypted traffic decryption, the A10 Defend Next-Gen WAF (incorporating ThreatX), and the A10 AI Firewall for protecting LLM and AI application traffic.
  Every ACOS device exposes the aXAPI v3 — a RESTful HTTPS interface that is the primary configuration and operational control plane for the platform, supporting ACOS 4.0.0 through 7.0.2. The aXAPI surface is exhaustive (the official Terraform provider exposes 3,627 resources) and is wrapped by official Ansible collections (a10-acos-axapi, a10-acos-cli), a Python client (acos-client), the Thunder Kubernetes Connector (TKC, with 24 CRDs for pod-driven VIP automation), and integrations for OpenStack Octavia, Neutron LBaaS, AWS CloudFormation, Azure ARM, VMware vSphere, Helm, and Prometheus. A10 reported record annual revenue of $290.6M in FY2025 (up 11.0% year over year) under CEO Dhrupad Trivedi, serving 7,700+ customers across 117 countries.'
examples:
- key_count: 2
  name: A10 Networks Auth Example
  slug: a10-networks-auth-example
- key_count: 2
  name: A10 Networks Create Virtual Server Example
  slug: a10-networks-create-virtual-server-example
finops:
- has_sources: true
  method: generated
  name: A10 Networks Finops
  primary_unit: capacity-unit
  service_category: Networking and Security
  slug: a10-networks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/a10-networks.png
json_schemas:
- name: A10 ACOS Real Server
  property_count: 9
  slug: a10-networks-server
- name: A10 ACOS SLB Service Group
  property_count: 8
  slug: a10-networks-service-group
- name: A10 ACOS Virtual Server
  property_count: 7
  slug: a10-networks-virtual-server
json_structures:
- name: A10 Networks Virtual Server Structure
  property_count: 0
  slug: a10-networks-virtual-server-structure
jsonld:
- class_count: 0
  name: A10 Networks Context
  property_count: 5
  slug: a10-networks-context
layout: provider
modified: '2026-05-25'
name: A10 Networks
nav: Providers
network: true
overview: 'A10 Networks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, SLB Health Monitor API, SLB Server API, and 3 more. Tagged areas include Application Delivery, Load Balancing, DDoS Protection, Application Delivery Controller, and Network Security.


  The A10 Networks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  A10 Networks'' developer surface includes authentication, documentation, support, engineering blog, YouTube channel, GitHub presence, API reference, and 41 more developer resources.'
plans:
- name: A10 Networks Plans Pricing
  plan_count: 6
  slug: a10-networks-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: A10 Networks Rate Limits
  slug: a10-networks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: A10 Networks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: a10-networks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: A10 Networks API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: a10-networks-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.09
  coverage:
    artifact_dirs: 34
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 36.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/a10-networks/a10-networks-2026-06-20T162934.png
security:
- kind: authentication
  name: A10 Networks Authentication
  slug: a10-networks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: A10 Networks Domain Security
  slug: a10-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: a10-networks-authenticate
  slug: a10-networks-authenticate
  url: https://artifacts.apis.io/a10-networks/skills/a10-networks-authenticate.md
- name: a10-networks-create-slb-server
  slug: a10-networks-create-slb-server
  url: https://artifacts.apis.io/a10-networks/skills/a10-networks-create-slb-server.md
- name: a10-networks-create-virtual-server
  slug: a10-networks-create-virtual-server
  url: https://artifacts.apis.io/a10-networks/skills/a10-networks-create-virtual-server.md
slug: a10-networks
tags:
- Application Delivery
- Load Balancing
- DDoS Protection
- Application Delivery Controller
- Network Security
- Web Application Firewall
- SSL Decryption
- CGNAT
- Cybersecurity
- Infrastructure
- Kubernetes
- Terraform
- Ansible
- REST API
- Networking
website: https://www.a10networks.com
---
