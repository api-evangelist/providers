---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/acacia/hosts/acacia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acacia-hosts.yml
- group: other
  href: https://artifacts.apis.io/acacia/vendors/acacia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acacia-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://acacia-inc.com/resource-type/newsroom/
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: auth
  href: https://artifacts.apis.io/acacia/security/acacia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acacia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acacia-inc.com
- group: company
  title: ''
  type: Blog
  url: https://acacia-inc.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://acacia-inc.com/support-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acacia-inc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acacia-inc.com/terms-of-use/
coverage:
  checked: '2026-11-25'
  detail: Acacia (Cisco) sells coherent optical modules and DSP components; acacia-inc.com links no developer docs, and pre-flight found no OpenAPI, AsyncAPI, GraphQL or MCP on acacia-inc.com or api.acacia-inc.com.
  evidence:
  - status: 200
    url: https://acacia-inc.com
  - status: 200
    url: https://acacia-inc.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Acacia (Acacia Communications) is a coherent optical networking company, an early Matrix Partners portfolio company that was acquired by Cisco. Acacia designs and manufactures high-speed coherent optical interconnect solutions built on silicon photonics, low-power DSP, and 3D siliconization, including performance-optimized modules (AC1200, CIM 8), MSA pluggable modules (CFP, CFP2, OSFP, QSFP-DD, QSFP28), and client optics components (PAM4 DSP, optical engines). These power AI scale-out and scale-across fabrics, data center interconnect, metro and long-haul networks, submarine cables, access and cable networks, and space communications. Acacia is a hardware/components provider and does not publish a public developer API or programmatic platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acacia.png
layout: provider
modified: '2026-08-19'
name: Acacia
nav: Providers
network: true
overview: 'Acacia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier, Optical Networking, Silicon Photonics, and Semiconductors.


  Acacia''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acacia/acacia-2026-07-25T181415.png
security:
- kind: domain-security
  name: Acacia Domain Security
  slug: acacia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acacia
tags:
- Company
- Frontier
- Optical Networking
- Silicon Photonics
- Semiconductors
- Networking Hardware
- Data Center Interconnect
- Coherent Optics
website: https://acacia-inc.com
---
