---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://conceptdrop.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.hiresource.io/ — a different registrable domain (conceptdrop.com -> hiresource.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/nexus-ai/security/nexus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conceptdrop.com
- group: company
  title: ''
  type: Blog
  url: https://www.hiresource.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hiresource.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiresource.io/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://app.hiresource.io/user/register/member
- group: start
  title: ''
  type: Login
  url: https://app.hiresource.io
created: '2026-07-17'
description: Surfaced in the API Evangelist network as "Nexus AI", a 500 Global portfolio lead, but its recorded domain conceptdrop.com now permanently redirects (301) to hiresource.io — the site of Source (formerly ConceptDrop), a freelance creative-talent management platform. Source lets teams find, vet, and manage freelance designers, writers, animators, and consultants through a single contract with a dedicated account manager, replacing traditional creative-agency procurement. The customer application lives at app.hiresource.io; the public site is a WordPress marketing property. During enrichment no public developer API, developer portal, OpenAPI/AsyncAPI spec, MCP server, or /.well-known discovery surface was found — this remains a non-API company profile.
image: https://www.hiresource.io/wp-content/uploads/2024/03/Final-Source-Logos-03-300x300.png
layout: provider
modified: '2026-07-20'
name: Nexus AI
nav: Providers
network: true
overview: 'Nexus AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelance, Talent Marketplace, Creative Services, and Staffing.


  Nexus AI''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/nexus-ai/nexus-ai-2026-08-07T185219.png
security:
- kind: domain-security
  name: Nexus AI Domain Security
  slug: nexus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nexus-ai
tags:
- Company
- Freelance
- Talent Marketplace
- Creative Services
- Staffing
- Outsourcing
- Design
website: https://conceptdrop.com
---
