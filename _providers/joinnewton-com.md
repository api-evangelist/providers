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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/joinnewton-com/lifecycle/joinnewton-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/joinnewton-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/joinnewton-com/llms/joinnewton-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joinnewton-com-llms.txt
- group: other
  href: https://artifacts.apis.io/joinnewton-com/hosts/joinnewton-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinnewton-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/joinnewton-com/integrations/joinnewton-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/joinnewton-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/joinnewton-com/security/joinnewton-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinnewton-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinnewton.com
- group: company
  title: ''
  type: Blog
  url: https://joinnewton.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.joinnewton.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinnewton.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinnewton.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinnewton.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/newtonhq
created: '2026-12-17'
description: Newton (operated by Hemingway, AI Inc., founded 2024, backed by Y Combinator) builds an AI-native platform for the dental front office. It unifies a cloud phone system, inbound call handling, patient outreach and recall (Engage), insurance eligibility verification and revenue-cycle work, and growth analytics, serving independent practices, emerging groups and enterprise dental organizations in the US. No public developer API or documentation was found on its site.
image: https://framerusercontent.com/images/PFqOHyc1hpodknc9YfJJ7mVoTzk.svg
layout: provider
modified: '2026-12-17'
name: Newton
nav: Providers
network: true
overview: 'Newton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Artificial Intelligence, and Phone Systems.


  Newton''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Newton Plans Pricing
  plan_count: 0
  slug: joinnewton-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Newton Rate Limits
  slug: joinnewton-com-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Newton Domain Security
  slug: joinnewton-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinnewton-com
tags:
- Company
- Dental
- Healthcare
- Artificial Intelligence
- Phone Systems
- Insurance Eligibility
- Patient Engagement
- Practice Management
website: https://joinnewton.com
---
