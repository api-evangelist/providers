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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/well-known/latzerus-ch-latzerus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latzerus-ch-latzerus-security.txt
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/security/latzerus-ch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/latzerus-ch-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/latzerus-ch/llms/latzerus-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latzerus-ch-llms.txt
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/well-known/latzerus-ch-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latzerus-ch-www-security.txt
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/well-known/latzerus-ch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latzerus-ch-security.txt
- group: agent
  href: https://artifacts.apis.io/latzerus-ch/well-known/latzerus-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latzerus-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/latzerus-ch/hosts/latzerus-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latzerus-ch-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.latzerus.ch/datenschutz/
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/security/latzerus-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/latzerus-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/latzerus-ch/security/latzerus-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latzerus-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latzerus.ch/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.latzerus.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Latzerus is a Swiss knowledge project by Christoph Latzer offering over 150 free learning modules on sales and AI. It provides concise 5‑minute lessons for sales professionals and SMEs, focusing on practical AI tools like ChatGPT, Mistral AI, and Claude, without requiring registration or coaching. The platform aims to empower self‑learning in technical sales and AI integration.
image: https://www.latzerus.ch/images/og/latzerus-default.png
layout: provider
modified: '2026-11-14'
name: Latzerus
nav: Providers
network: true
overview: Latzerus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Artificial Intelligence, Education, Switzerland, and Free.
random_paper: 18
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 18.4
      score: 17.9
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latzerus-ch/latzerus-ch-2026-12-08T224010.png
security:
- kind: domain-security
  name: Latzerus Domain Security
  slug: latzerus-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Latzerus Vulnerability Disclosure
  slug: latzerus-ch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: latzerus-ch
tags:
- Sales
- Artificial Intelligence
- Education
- Switzerland
- Free
- Knowledge
website: https://latzerus.ch/
---
