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
  href: https://artifacts.apis.io/trevena/hosts/trevena-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trevena-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trevena.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trevena.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/trevena/security/trevena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trevena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trevena.com
coverage:
  checked: '2026-12-25'
  detail: The company website provides no developer or API documentation.
  evidence:
  - status: 200
    url: https://www.trevena.com
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Trevena, Inc. is an innovative biopharmaceutical company focused on developing novel therapies for central nervous system (CNS) disorders. Leveraging Nobel‑prize‑winning research, Trevena advances breakthrough medicines such as OLINVYK® (oliceridine) to address critical patient needs. The company provides extensive information on its pipeline, products, medical affairs, investor relations, and corporate governance through its website.
image: https://d1io3yog0oux5.cloudfront.net/_507ea88df5b12ccaf64e087616d7f9bb/trevena/db/796/6729/social_image_resized.png
layout: provider
modified: '2026-12-25'
name: Trevena
nav: Providers
network: true
overview: Trevena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, CNS, Pharmaceuticals, and Innovation.
random_paper: 37
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trevena Domain Security
  slug: trevena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trevena
tags:
- Company
- Biopharma
- CNS
- Pharmaceuticals
- Innovation
website: https://www.trevena.com
---
