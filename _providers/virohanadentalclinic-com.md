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
    agent_card: conformant
    agent_skills: false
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/virohanadentalclinic-com/security/virohanadentalclinic-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/virohanadentalclinic-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/virohanadentalclinic-com/llms/virohanadentalclinic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virohanadentalclinic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/virohanadentalclinic-com/a2a/virohanadentalclinic-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/virohanadentalclinic-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/virohanadentalclinic-com/mcp/virohanadentalclinic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/virohanadentalclinic-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/virohanadentalclinic-com/well-known/virohanadentalclinic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virohanadentalclinic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/virohanadentalclinic-com/well-known/virohanadentalclinic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virohanadentalclinic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/virohanadentalclinic-com/hosts/virohanadentalclinic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virohanadentalclinic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/virohanadentalclinic-com/vendors/virohanadentalclinic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/virohanadentalclinic-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://virohanadentalclinic.com/blog
- group: auth
  href: https://artifacts.apis.io/virohanadentalclinic-com/security/virohanadentalclinic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/virohanadentalclinic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/virohanadentalclinic-com/security/virohanadentalclinic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virohanadentalclinic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virohanadentalclinic.com/
coverage:
  checked: '2026-11-28'
  detail: Virohana Dental Clinic is a dental practice and does not provide a software API.
  evidence:
  - status: 200
    url: https://virohanadentalclinic.com/
  reason: not-a-software-company
  state: none
created: '2026-11-28'
description: Virohana Dental Clinic, based in Bengaluru, India, specializes in basal dental implants, same‑day fixed teeth, laser dentistry, orthodontics, cosmetic dentistry and full‑mouth rehabilitation. Led by Dr Roshini Shetty, a certified basal implantologist with over 15 years of experience, the clinic offers consultations, advanced dental procedures, and personalized care for patients with various dental needs.
image: https://virohanadentalclinic.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at virohanadentalclinic.com.
  name: Virohana Dental Clinic MCP Server
  slug: virohanadentalclinic-com-mcp-yml
modified: '2026-11-28'
name: Virohana Dental Clinic
nav: Providers
network: true
overview: 'Virohana Dental Clinic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Healthcare, Bengaluru, Implants, and Cosmetic Dentistry.


  Virohana Dental Clinic''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Virohana Dental Clinic Domain Security
  slug: virohanadentalclinic-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Virohana Dental Clinic Vulnerability Disclosure
  slug: virohanadentalclinic-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: virohanadentalclinic-com
tags:
- Dental
- Healthcare
- Bengaluru
- Implants
- Cosmetic Dentistry
- Company
website: https://virohanadentalclinic.com/
---
