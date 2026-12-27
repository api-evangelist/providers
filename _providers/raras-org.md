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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for rare disease information and resources
  name: Raras API
  slug: raras-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/raras-org/security/raras-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/raras-org-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/raras-org/llms/raras-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raras-org-llms.txt
- group: other
  href: https://artifacts.apis.io/raras-org/a2a/raras-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/raras-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/raras-org/mcp/raras-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raras-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/raras-org/well-known/raras-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raras-org-security.txt
- group: agent
  href: https://artifacts.apis.io/raras-org/well-known/raras-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raras-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/raras-org/hosts/raras-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raras-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/raras-org/vendors/raras-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raras-org-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://raras.org/login
- group: auth
  href: https://artifacts.apis.io/raras-org/security/raras-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raras-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/raras-org/security/raras-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raras-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raras.org/
- group: docs
  title: ''
  type: Documentation
  url: https://raras.org/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raras.org/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raras.org/termos
coverage:
  checked: '2026-11-23'
  detail: API base URL redirects to a login page requiring authentication
  evidence:
  - status: 307
    url: https://raras.org/api
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Raras.org is a Brazilian platform dedicated to rare diseases, providing an extensive encyclopedia of over 10,000 rare conditions, genetic information, and patient support resources. Leveraging AI, it connects patients, clinicians, and researchers, offering digital medical records, community forums, and a WhatsApp assistant. The mission is to ensure no rare disease remains obscure, accelerating diagnoses and fostering collaboration across the healthcare ecosystem.
image: https://raras.org/opengraph-image?4d44cdadcceaad1d
layout: provider
mcp_servers:
- description: Remote MCP server at raras.org.
  name: Raras.org MCP Server
  slug: raras-org-mcp-yml
modified: '2026-11-22'
name: Raras.org
nav: Providers
network: true
overview: 'Raras.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Rare Disease, Brazil, Artificial Intelligence, and Patient Support.


  Raras.org''s developer surface includes documentation and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 12.1
      score: 20.0
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raras.org Domain Security
  slug: raras-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Raras.org Vulnerability Disclosure
  slug: raras-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: raras-org
tags:
- Health
- Rare Disease
- Brazil
- Artificial Intelligence
- Patient Support
website: https://raras.org/
---
