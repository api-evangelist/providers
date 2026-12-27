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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/us-renal-care/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/us-renal-care/llms/us-renal-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/us-renal-care-llms.txt
- group: other
  href: https://artifacts.apis.io/us-renal-care/hosts/us-renal-care-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/us-renal-care-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.usrenalcare.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.usrenalcare.com/Newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.usrenalcare.com/about/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USRenalCare
- group: auth
  href: https://artifacts.apis.io/us-renal-care/security/us-renal-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-renal-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usrenalcare.com
created: '2026-12-25'
description: U.S. Renal Care is a leading provider of in‑center and home dialysis services across the United States. It offers comprehensive kidney care, including dialysis treatment, patient education, and support for nephrologists. The company operates numerous dialysis centers, focusing on improving patient outcomes and quality of life for those living with kidney disease.
layout: provider
modified: '2026-12-25'
name: U.S. Renal Care
nav: Providers
network: true
overview: 'U.S. Renal Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dialysis, Kidney Care, and Medical Services.


  U.S. Renal Care''s developer surface includes support and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: U.S. Renal Care Domain Security
  slug: us-renal-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: us-renal-care
tags:
- Company
- Healthcare
- Dialysis
- Kidney Care
- Medical Services
website: https://www.usrenalcare.com
---
