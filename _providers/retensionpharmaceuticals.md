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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to public site information via Wix Model Context Protocol (MCP)
  name: Retension Pharmaceuticals API
  slug: retension-pharmaceuticals-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/retensionpharmaceuticals/conformance/retensionpharmaceuticals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/retensionpharmaceuticals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/retensionpharmaceuticals/llms/retensionpharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/retensionpharmaceuticals-llms.txt
- group: agent
  href: https://artifacts.apis.io/retensionpharmaceuticals/mcp/retensionpharmaceuticals-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/retensionpharmaceuticals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/retensionpharmaceuticals/well-known/retensionpharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/retensionpharmaceuticals-well-known.yml
- group: other
  href: https://artifacts.apis.io/retensionpharmaceuticals/hosts/retensionpharmaceuticals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/retensionpharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/retensionpharmaceuticals/vendors/retensionpharmaceuticals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/retensionpharmaceuticals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/retensionpharmaceuticals/security/retensionpharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retensionpharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.retensionpharmaceuticals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.retensionpharmaceuticals.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.retensionpharmaceuticals.com/clinical
- group: docs
  title: ''
  type: Documentation
  url: https://www.retensionpharmaceuticals.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.retensionpharmaceuticals.com/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.retensionpharmaceuticals.com
- group: company
  title: ''
  type: Careers
  url: https://www.retensionpharmaceuticals.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.retensionpharmaceuticals.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.retensionpharmaceuticals.com/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.retensionpharmaceuticals.com/cookie-policy
coverage:
  checked: '2026-12-20'
  detail: The provider's site offers only a Wix MCP endpoint and no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://www.retensionpharmaceuticals.com/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Retension Pharmaceuticals is a clinical-stage biopharmaceutical company developing next-generation therapies for hypertension. The company advances novel therapies for the millions of patients whose hypertension remains uncontrolled on existing treatments, focusing on investigational compounds such as RTN-001. It provides information on its clinical programs, scientific advisory board, and investor relations, and offers contact channels for partnerships and media inquiries.
image: https://www.retensionpharmaceuticals.com/assets/home-hero-old-young.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.retensionpharmaceuticals.com.
  name: Retension Pharmaceuticals MCP Server
  slug: retensionpharmaceuticals-mcp-yml
modified: '2026-12-20'
name: Retension Pharmaceuticals
nav: Providers
network: true
overview: 'Retension Pharmaceuticals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Hypertension, Clinical Stage, and Therapeutics.


  Retension Pharmaceuticals'' developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Retension Pharmaceuticals Domain Security
  slug: retensionpharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: retensionpharmaceuticals
tags:
- Company
- Biopharma
- Hypertension
- Clinical Stage
- Therapeutics
website: https://www.retensionpharmaceuticals.com/
---
