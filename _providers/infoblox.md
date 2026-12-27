---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Infoblox Agentic Access
  operation_count: 31
  slug: infoblox-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 1
apis:
- description: API for configuring DNS settings within the BloxOne platform. Manages DNS server configurations, views, ACLs, forwarding rules, and other DNS infrastructure settings through the Cloud Service Platform
  name: Infoblox BloxOne DNS Configuration API
  slug: infoblox-bloxone-dns-configuration-api
- description: API for managing DNS data records within the BloxOne platform. Provides endpoints for creating, reading, updating, and deleting DNS resource records including A, AAAA, CNAME, MX, TXT, and other record
  name: Infoblox BloxOne DNS Data API
  slug: infoblox-bloxone-dns-data-api
- description: API for IP address management and DHCP protocol features within the BloxOne platform. Provides visibility and provisioning tools to manage networking spaces, monitoring and reporting of IP address inf
  name: Infoblox BloxOne IPAM/DHCP API
  slug: infoblox-bloxone-ipamdhcp-api
- description: API for managing TSIG and other keys used in DDI operations within the BloxOne platform. Handles creation and management of authentication keys used for securing DNS zone transfers and dynamic updates
  name: Infoblox BloxOne DDI Keys API
  slug: infoblox-bloxone-ddi-keys-api
- description: API for managing anycast configurations within the BloxOne platform. Enables high availability configuration of Infoblox applications running on customer premises by managing anycast addressing and ro
  name: Infoblox BloxOne Anycast Configuration API
  slug: infoblox-bloxone-anycast-configuration-api
- description: API for managing BloxOne Cloud infrastructure components. Provides endpoints for managing on-premises hosts, service configurations, and infrastructure resources within the Infoblox Cloud Service Plat
  name: Infoblox BloxOne Infrastructure Management API
  slug: infoblox-bloxone-infrastructure-management-api
- description: API for provisioning and activating on-premises hosts within the BloxOne platform. Handles the host activation workflow including zero touch provisioning and bootstrap configuration for on-prem deploy
  name: Infoblox BloxOne Host Activation API
  slug: infoblox-bloxone-host-activation-api
- description: API for managing DNS Forwarding Proxy (DFP) configurations within BloxOne Threat Defense. Enforces DNS client-based security policies at remote sites by forwarding DNS queries through the Infoblox clo
  name: Infoblox BloxOne DNS Forwarding Proxy API
  slug: infoblox-bloxone-dns-forwarding-proxy-api
- description: API for managing BloxOne Threat Defense Cloud firewall policies and security lists. Provides visibility into infected and compromised devices on the network and allows management of security policies,
  name: Infoblox BloxOne Firewall API
  slug: infoblox-bloxone-firewall-api
- description: API for configuring BloxOne Threat Defense Cloud redirect behavior. Allows configuring traffic redirection to the Infoblox server or custom destinations when threats are detected, and manages redirect
  name: Infoblox BloxOne Redirect API
  slug: infoblox-bloxone-redirect-api
- description: API for managing software upgrade policies for BloxOne on-premises hosts. Allows scheduling and configuring software and configuration updates for deployed BloxOne infrastructure components.
  name: Infoblox BloxOne Upgrade Policy API
  slug: infoblox-bloxone-upgrade-policy-api
- description: 'API for threat intelligence, security analytics, and DNS firewall capabilities. Provides programmatic access to BloxOne Threat Defense features including security policy management, threat feeds, and '
  name: Infoblox Threat Defense API
  slug: infoblox-threat-defense-api
- description: 'Threat Intelligence Data Exchange (TIDE) API for submitting and retrieving threat indicators. Provides access to indicators of compromise in the TIDE database in multiple formats including JSON, XML, '
  name: Infoblox TIDE API
  slug: infoblox-tide-api
- description: Threat research API that provides contextual information from multiple sources simultaneously for a given indicator. Supports lookups on IPs, URLs, domains, hostnames, email addresses, and file hashes
  name: Infoblox Dossier API
  slug: infoblox-dossier-api
- description: RESTful API for the Infoblox NetMRI network change and configuration management platform. Enables automation of network device provisioning, security compliance checks, configuration management, and n
  name: Infoblox NetMRI API
  slug: infoblox-netmri-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing DHCP ranges, fixed addresses, leases, and DHCP option configurations.
  name: Infoblox DHCP API
  phrasing_intents:
  - id: listDHCPRanges
    intent: List DHCP address ranges
    question: Which IP ranges are defined for DHCP in a network?
  - id: createDHCPRange
    intent: Create a DHCP range
    question: How do I define a new pool of IP addresses for DHCP clients?
  - id: listFixedAddresses
    intent: List DHCP fixed address reservations
    question: Which MAC addresses have fixed IP reservations?
  - id: createFixedAddress
    intent: Create a DHCP fixed address reservation
    question: How do I reserve a specific IP for a device by MAC address?
  - id: listDHCPLeases
    intent: List active DHCP leases
    question: Which devices currently hold DHCP leases?
  phrasing_ops: 5
  slug: infoblox-dhcp-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing DNS resource records including A, AAAA, CNAME, MX, PTR, TXT, SRV, and NS records.
  name: Infoblox DNS Records API
  phrasing_intents:
  - id: listARecords
    intent: List DNS A records
    question: Which A records point to a given IPv4 address?
  - id: createARecord
    intent: Create a DNS A record
    question: How do I map a domain name to an IPv4 address?
  - id: getARecord
    intent: Get a DNS A record
    question: What IP address does a particular A record resolve to?
  - id: updateARecord
    intent: Update a DNS A record
    question: How do I change the IP address of an existing A record?
  - id: deleteARecord
    intent: Delete a DNS A record
    question: How do I remove an A record?
  - id: listAAAARecords
    intent: List DNS AAAA records
    question: Which AAAA records exist for a domain name?
  - id: createAAAARecord
    intent: Create a DNS AAAA record
    question: How do I map a domain name to an IPv6 address?
  - id: listCNAMERecords
    intent: List DNS CNAME records
    question: Which CNAME records alias a given domain name?
  phrasing_ops: 17
  slug: infoblox-dns-records-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing authoritative DNS zones, delegated zones, forward zones, and stub zones.
  name: Infoblox DNS Zones API
  phrasing_intents:
  - id: listAuthoritativeZones
    intent: List authoritative DNS zones
    question: Which forward and reverse zones are authoritative in a view?
  - id: createAuthoritativeZone
    intent: Create an authoritative DNS zone
    question: How do I add a new forward zone to a DNS view?
  - id: listForwardZones
    intent: List forward DNS zones
    question: Which zones forward queries to external DNS servers?
  phrasing_ops: 3
  slug: infoblox-dns-zones-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing Grid members, properties, and services.
  name: Infoblox Grid API
  phrasing_intents:
  - id: getGrid
    intent: Get the Grid configuration and status
    question: What is the current configuration and status of my Infoblox Grid?
  - id: listMembers
    intent: List Grid members
    question: Which appliances are members of my Grid?
  phrasing_ops: 2
  slug: infoblox-grid-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing IP addresses, querying address utilization, and performing next available IP lookups.
  name: Infoblox IP Address Management API
  phrasing_intents:
  - id: listIPv4Addresses
    intent: List IPv4 addresses
    question: Which IPv4 addresses are in use in a network?
  phrasing_ops: 1
  slug: infoblox-ip-address-management-api
- baseURL: https://{grid-master}/wapi/v2.12
  baseurl_source: declared
  description: Operations for managing IPv4 and IPv6 networks, network containers, and network views.
  name: Infoblox Networks API
  phrasing_intents:
  - id: listNetworks
    intent: List IPv4 networks
    question: Which IPv4 subnets are configured in Infoblox?
  - id: createNetwork
    intent: Create an IPv4 network
    question: How do I add a new subnet to Infoblox?
  - id: listNetworkViews
    intent: List network views
    question: What network views exist in my Infoblox environment?
  phrasing_ops: 3
  slug: infoblox-networks-api
artifact_total: 73
collections:
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP API
  slug: postman-infoblox-dhcp-api
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP DNS Records API
  slug: postman-infoblox-dns-records-api
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP DNS Zones API
  slug: postman-infoblox-dns-zones-api
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP Grid API
  slug: postman-infoblox-grid-api
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP IP Address Management API
  slug: postman-infoblox-ip-address-management-api
- collection_type: postman
  name: Infoblox WAPI (Web API) DHCP Networks API
  slug: postman-infoblox-networks-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP API
  slug: open-infoblox-dhcp-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP DNS Records API
  slug: open-infoblox-dns-records-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP DNS Zones API
  slug: open-infoblox-dns-zones-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP Grid API
  slug: open-infoblox-grid-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP IP Address Management API
  slug: open-infoblox-ip-address-management-api
- collection_type: open
  name: Infoblox WAPI (Web API) DHCP Networks API
  slug: open-infoblox-networks-api
- collection_type: open
  name: Infoblox WAPI (Web API)
  slug: open-infoblox-wapi
common:
- group: commercial
  href: https://artifacts.apis.io/infoblox/plans/infoblox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infoblox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/infoblox/rate-limits/infoblox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infoblox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infoblox/finops/infoblox-finops.yml
  title: ''
  type: FinOps
  url: finops/infoblox-finops.yml
- group: other
  href: https://artifacts.apis.io/infoblox/capabilities/infoblox-capability-edges.yml
  title: Infoblox Business Capability Map
  type: CapabilityMap
  url: capabilities/infoblox-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/infoblox/overview
- group: agent
  href: https://artifacts.apis.io/infoblox/agentic-access/infoblox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infoblox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/infoblox/security/infoblox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infoblox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infoblox/security/infoblox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infoblox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/infoblox/authentication/infoblox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infoblox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infoblox
- group: start
  title: ''
  type: Portal
  url: https://www.infoblox.com/developer-portal/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.infoblox.com/developer-portal/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infoblox.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.infoblox.com/
- group: operate
  title: ''
  type: Community
  url: https://community.infoblox.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infoblox.com/
- group: operate
  title: ''
  type: Support
  url: https://www.infoblox.com/support/
- group: company
  title: ''
  type: Website
  url: https://www.infoblox.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infoblox.com/company/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infoblox.com/company/legal/website-terms-and-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infobloxopen
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.infoblox.com/space/BloxOneInfrastructure/332366018/BloxOne+Release+Notes
- group: start
  title: ''
  type: Console
  url: https://csp.infoblox.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.infoblox.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://infoblox.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/infoblox/terms/infoblox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infoblox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infoblox/privacy/infoblox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infoblox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infoblox/eligibility/infoblox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infoblox-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infoblox/data-license/infoblox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infoblox-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/infobloxopen/devedge-claude-plugins
created: '2024-01-15'
description: Infoblox is a networking and cybersecurity company providing DDI (DNS, DHCP, and IPAM) solutions and protective DNS-layer security services. Its product portfolio spans the Universal DDI suite for unified hybrid and multi-cloud network services, NIOS DDI for on-premises deployments, NIOS-X as a Service, Threat Defense for DNS-layer security, threat intelligence (TIDE) and research (Dossier), and NetMRI for network change and configuration management.
finops:
- has_sources: true
  method: generated
  name: Infoblox Finops
  primary_unit: protected-asset-year
  service_category: Network Services + Security
  slug: infoblox-finops
  template: false
image: https://www.infoblox.com/wp-content/uploads/infoblox-logo.svg
json_schemas:
- name: DHCPLease
  property_count: 8
  slug: infoblox-dhcplease
- name: DHCPRange
  property_count: 7
  slug: infoblox-dhcprange
- name: DHCPRangeCreate
  property_count: 5
  slug: infoblox-dhcprangecreate
- name: Error
  property_count: 3
  slug: infoblox-error
- name: FixedAddress
  property_count: 6
  slug: infoblox-fixedaddress
- name: FixedAddressCreate
  property_count: 4
  slug: infoblox-fixedaddresscreate
- name: Grid
  property_count: 4
  slug: infoblox-grid
- name: IPv4Address
  property_count: 10
  slug: infoblox-ipv4address
- name: Member
  property_count: 5
  slug: infoblox-member
- name: Network
  property_count: 5
  slug: infoblox-network
- name: NetworkCreate
  property_count: 3
  slug: infoblox-networkcreate
- name: NetworkView
  property_count: 4
  slug: infoblox-networkview
- name: RecordA
  property_count: 9
  slug: infoblox-recorda
- name: RecordAAAA
  property_count: 6
  slug: infoblox-recordaaaa
- name: RecordAAAACreate
  property_count: 4
  slug: infoblox-recordaaaacreate
- name: RecordACreate
  property_count: 6
  slug: infoblox-recordacreate
- name: RecordAUpdate
  property_count: 6
  slug: infoblox-recordaupdate
- name: RecordCNAME
  property_count: 6
  slug: infoblox-recordcname
- name: RecordCNAMECreate
  property_count: 4
  slug: infoblox-recordcnamecreate
- name: RecordHost
  property_count: 5
  slug: infoblox-recordhost
- name: RecordHostCreate
  property_count: 4
  slug: infoblox-recordhostcreate
- name: RecordMX
  property_count: 6
  slug: infoblox-recordmx
- name: RecordMXCreate
  property_count: 5
  slug: infoblox-recordmxcreate
- name: RecordPTR
  property_count: 5
  slug: infoblox-recordptr
- name: RecordPTRCreate
  property_count: 4
  slug: infoblox-recordptrcreate
- name: RecordTXT
  property_count: 5
  slug: infoblox-recordtxt
- name: RecordTXTCreate
  property_count: 4
  slug: infoblox-recordtxtcreate
- name: ZoneAuth
  property_count: 6
  slug: infoblox-zoneauth
- name: ZoneAuthCreate
  property_count: 4
  slug: infoblox-zoneauthcreate
- name: ZoneForward
  property_count: 5
  slug: infoblox-zoneforward
json_structures:
- name: Infoblox Structure
  property_count: 0
  slug: infoblox-structure
layout: provider
modified: '2026-05-19'
name: Infoblox
nav: Providers
network: true
overview: 'Infoblox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including DHCP API, DNS Records API, DNS Zones API, and 18 more. Tagged areas include Cloud, DDI, DHCP, DNS, and IPAM.


  The Infoblox catalog on APIs.io includes 1 Spectral governance ruleset.


  Infoblox''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, support, changelog, and 23 more developer resources.'
plans:
- name: Infoblox Plans Pricing
  plan_count: 3
  slug: infoblox-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Infoblox Rate Limits
  slug: infoblox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Infoblox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: infoblox-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.86
  coverage:
    artifact_dirs: 31
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 70.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infoblox/infoblox-2026-06-20T183337.png
security:
- kind: authentication
  name: Infoblox Authentication
  slug: infoblox-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Infoblox Domain Security
  slug: infoblox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Infoblox Trust Center
  slug: infoblox-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR, FIPS 140
slug: infoblox
tags:
- Cloud
- DDI
- DHCP
- DNS
- IPAM
- Network Management
- Security
- Threat Intelligence
website: https://www.infoblox.com/
---
