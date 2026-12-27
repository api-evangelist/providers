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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/onemednet/llms/onemednet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onemednet-llms.txt
- group: other
  href: https://artifacts.apis.io/onemednet/hosts/onemednet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onemednet-hosts.yml
- group: other
  href: https://artifacts.apis.io/onemednet/vendors/onemednet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onemednet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onemednet.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onemednet.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.onemednet.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.onemednet.com/blog
- group: auth
  href: https://artifacts.apis.io/onemednet/security/onemednet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onemednet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onemednet.com/
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.onemednet.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OneMedNet Corporation provides first‑party real‑world clinical data for life‑science researchers and health‑system partners. Leveraging a network of U.S. providers, it aggregates longitudinal, multimodal patient‑level records—including encounters, labs, devices, therapies and diagnostics—into a HIPAA‑safe‑harbor data platform. The service supports cohort feasibility checks, data exploration, and secure data exchange via its BEAM platform, enabling pharmaceutical, biotech and academic users to accelerate research while maintaining privacy compliance.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_7s5c8nvssh9xes3vn80pd7trc8/99ab5992a971436ca510d642c206767b_1797359951778.png
layout: provider
modified: '2026-12-17'
name: OneMedNet Corporation
nav: Providers
network: true
overview: 'OneMedNet Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Real-World Data, Life Sciences, and Data Platform.


  OneMedNet Corporation''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.32
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneMedNet Corporation Domain Security
  slug: onemednet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onemednet
tags:
- Company
- Healthcare
- Real-World Data
- Life Sciences
- Data Platform
website: https://www.onemednet.com/
---
