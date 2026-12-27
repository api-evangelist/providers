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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/findabis-com/security/findabis-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/findabis-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/findabis-com/llms/findabis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findabis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findabis-com/mcp/findabis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findabis-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/findabis-com/well-known/findabis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findabis-com-security.txt
- group: auth
  href: https://artifacts.apis.io/findabis-com/well-known/findabis-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findabis-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/findabis-com/well-known/findabis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findabis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findabis-com/hosts/findabis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findabis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findabis-com/vendors/findabis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findabis-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findabis.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findabis.com/policies/privacy
- group: start
  title: ''
  type: Login
  url: https://findabis.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Findabis
- group: auth
  href: https://artifacts.apis.io/findabis-com/security/findabis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findabis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findabis-com/security/findabis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findabis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findabis.com/
- group: company
  title: ''
  type: Blog
  url: https://findabis.com/api/feeds/blog.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/findabis/MCP
coverage:
  checked: '2026-11-08'
  detail: The provider’s website serves a JavaScript‑rendered ‘coming soon’ page with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://findabis.com/coming-soon
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Findabis is a UK directory of medical cannabis clinics, pharmacies, products and strains. It is funded by the clinics, pharmacies and suppliers that use its software, and by advertising from clinics, pharmacies, brands and suppliers. The platform aims to map and provide information on medical cannabis prescribing and dispensing across the United Kingdom, supporting patients and healthcare providers.
image: https://findabis.com/coming-soon/opengraph-image-19ocau?f9e5210aabc9f457
layout: provider
mcp_servers:
- description: Remote MCP server at api.findabis.com.
  name: Findabis MCP Server
  slug: findabis-com-mcp-yml
modified: '2026-11-08'
name: Findabis
nav: Providers
network: true
overview: 'Findabis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Cannabis, United Kingdom, Healthcare, and Directory.


  Findabis'' developer surface includes engineering blog and 16 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 15.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 68.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findabis Domain Security
  slug: findabis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Findabis Vulnerability Disclosure
  slug: findabis-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: findabis-com
tags:
- Company
- Medical Cannabis
- United Kingdom
- Healthcare
- Directory
website: https://findabis.com/
---
