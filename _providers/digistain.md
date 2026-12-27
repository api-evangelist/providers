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
  href: https://artifacts.apis.io/digistain/llms/digistain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digistain-llms.txt
- group: other
  href: https://artifacts.apis.io/digistain/hosts/digistain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digistain-hosts.yml
- group: auth
  href: https://artifacts.apis.io/digistain/security/digistain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digistain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digistain.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://digistain.co.uk/digistain-blog/
- group: operate
  title: ''
  type: Support
  url: https://digistain.co.uk/contact-digistain/
- group: operate
  title: ''
  type: FAQ
  url: https://digistain.co.uk/frequently-asked-questions-clinicians/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digistain.co.uk/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digistain.co.uk/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digistain/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@digistain
- group: other
  title: ''
  type: X
  url: https://x.com/digistain
created: '2026-12-15'
description: Digistain Limited is a UK medical-diagnostics company, based in Newport Pagnell and backed by Y Combinator, that offers Digistain®, an MHRA-registered breast cancer recurrence-risk test for professional use. The test uses AI-assisted mid-infrared spectral imaging of tissue specimens to estimate the risk of recurrence after surgery and help guide treatment. Results are returned within 1-2 days of the specimen reaching its UK laboratory. The company has no public developer API.
image: https://digistain.co.uk/wp-content/uploads/2022/03/digistain_icon.png
layout: provider
modified: '2026-12-15'
name: Digistain
nav: Providers
network: true
overview: 'Digistain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Diagnostics, Cancer, and Breast Cancer.


  Digistain''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Digistain Domain Security
  slug: digistain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digistain
tags:
- Company
- Healthcare
- Medical Diagnostics
- Cancer
- Breast Cancer
- Artificial Intelligence
- Digital Pathology
- Y Combinator
website: https://digistain.co.uk/
---
