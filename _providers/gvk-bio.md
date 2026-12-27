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
- group: agent
  href: https://artifacts.apis.io/gvk-bio/llms/gvk-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gvk-bio-llms.txt
- group: other
  href: https://artifacts.apis.io/gvk-bio/hosts/gvk-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gvk-bio-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aragen.com/utlities/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aragen.com/utlities/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.aragen.com/news/project-ascent-goes-live/
- group: other
  title: ''
  type: Leadership
  url: https://www.aragen.com/our-company/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/gvk-bio/security/gvk-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gvk-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aragen.com/
coverage:
  checked: '2026-12-03'
  detail: No public developer program or API documentation is available on the company's website.
  evidence:
  - status: 200
    url: https://www.aragen.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Aragen Life Sciences is a contract research and development organization (CRDMO) offering integrated drug discovery, development, and manufacturing services across small molecules and biologics. The company provides end‑to‑end solutions including target identification, lead optimization, process development, GMP manufacturing, and analytical services, supporting pharmaceutical and biotech clients worldwide.
image: https://www.aragen.com/wp-content/uploads/2021/07/PR-OG-Image.jpg
layout: provider
modified: '2026-12-02'
name: Aragen Life Sciences
nav: Providers
network: true
overview: Aragen Life Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRDMO, Drug Discovery, Biologics, and Contract Research.
random_paper: 7
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gvk-bio/gvk-bio-2026-12-08T213631.png
security:
- kind: domain-security
  name: Aragen Life Sciences Domain Security
  slug: gvk-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gvk-bio
tags:
- Company
- CRDMO
- Drug Discovery
- Biologics
- Contract Research
website: https://www.aragen.com/
---
