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
  href: https://artifacts.apis.io/lagunahealth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/lagunahealth/hosts/lagunahealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lagunahealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/lagunahealth/vendors/lagunahealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lagunahealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lagunahealth.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lagunahealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lagunahealth.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lagunahealth.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.lagunahealth.com/blog
- group: auth
  href: https://artifacts.apis.io/lagunahealth/security/lagunahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lagunahealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lagunahealth.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.lagunahealth.com/graphql
  - status: 403
    url: https://form.lagunahealth.com/mcp
  - status: 200
    url: https://www.lagunahealth.com
  reason: partner-login
  state: gated
created: '2026-12-05'
description: Laguna provides conversational AI solutions for healthcare organizations, enabling care teams to automate documentation, streamline member interactions, and gain real‑time insights. Their platform includes products like Laguna Companion, Laguna Insight, and LISA, targeting health plans, virtual‑care providers, and care management teams. The AI is trained, secure, and compliant with healthcare regulations, helping reduce administrative burden and improve care quality.
image: https://cdn.prod.website-files.com/6661bf40c63ce9ed1717f7a6/66a65ff72d9cc6dffc27de19_OG-Home-Human-Work%20(2).png
layout: provider
modified: '2026-12-05'
name: Laguna
nav: Providers
network: true
overview: 'Laguna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Conversational AI, Automation, and Compliance.


  Laguna''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 8.6
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lagunahealth/lagunahealth-2026-12-08T223838.png
security:
- kind: domain-security
  name: Laguna Domain Security
  slug: lagunahealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lagunahealth
tags:
- Healthcare
- Artificial Intelligence
- Conversational AI
- Automation
- Compliance
website: https://www.lagunahealth.com
---
