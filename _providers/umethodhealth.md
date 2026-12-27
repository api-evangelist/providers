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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/umethodhealth/integrations/umethodhealth-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/umethodhealth-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/umethodhealth/hosts/umethodhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/umethodhealth-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.umethod.com
- group: auth
  href: https://artifacts.apis.io/umethodhealth/security/umethodhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umethodhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://umethod.com/
- group: company
  title: ''
  type: Blog
  url: https://umethod.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://umethod.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umethod.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://portal.umethod.com/
- group: company
  title: ''
  type: Careers
  url: https://umethod.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/umethod
- group: company
  title: ''
  type: Twitter
  url: https://x.com/method_u
created: '2026-12-24'
description: uMETHOD Health, Inc. (uMETHOD) is a healthtech company applying AI to precision care for chronic diseases, with a focus on cognitive decline such as mild cognitive impairment and early-stage Alzheimer's disease. Its proprietary, patented Large Medical Model combines conventional AI algorithms with large language models to process a patient's EMR data, full medical history and lab values and produce evidence-linked "Next Best Medical Actions" and personalized care plans. Its RestoreU METHOD helps physicians analyze patient medical information and create evidence-based personalized care plans, delivered through a web portal for clinicians. No public developer API, documentation or developer portal was found on its site.
image: https://umethod.com/wordpress/wp-content/themes/umethod/img/umethod-logo-black-200px.svg
layout: provider
modified: '2026-12-24'
name: uMETHOD Health
nav: Providers
network: true
overview: 'uMETHOD Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Precision Medicine, and Chronic Disease.


  uMETHOD Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: uMETHOD Health Plans Pricing
  plan_count: 0
  slug: umethodhealth-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: uMETHOD Health Rate Limits
  slug: umethodhealth-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uMETHOD Health Domain Security
  slug: umethodhealth-domain-security
  summary_line: TLSv1.2 · DMARC
slug: umethodhealth
tags:
- Company
- Healthcare
- Artificial Intelligence
- Precision Medicine
- Chronic Disease
- Cognitive Health
- Alzheimers Disease
website: https://umethod.com/
---
