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
  href: https://artifacts.apis.io/sermatec/hosts/sermatec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sermatec-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sermatec.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sermatec.com/politique-de-confidentialite
- group: company
  title: ''
  type: Newsroom
  url: https://sermatec.com/en/news/
- group: auth
  href: https://artifacts.apis.io/sermatec/security/sermatec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sermatec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sermatec.com
coverage:
  checked: '2026-12-21'
  detail: No public API documentation or machine‑readable contract was found on sermatec.com or api.sermatec.com.
  evidence:
  - status: 200
    url: https://sermatec.com
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Sermatec is a French technology company that designs and manufactures innovative solutions for industry, food chain, recycling and innovation sectors. Based in Vineuil, France, it offers advanced plasma electrolytic polishing, deep‑tech technologies and digital services to help enterprises improve efficiency, sustainability and product quality. The company emphasizes research, engineering expertise and a commitment to French‑made excellence, serving clients worldwide with cutting‑edge technological solutions.
layout: provider
modified: '2026-12-21'
name: Sermatec
nav: Providers
network: true
overview: Sermatec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Manufacturing, Innovation, and France.
random_paper: 12
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sermatec Domain Security
  slug: sermatec-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sermatec
tags:
- Company
- Technology
- Manufacturing
- Innovation
- France
website: https://sermatec.com
---
