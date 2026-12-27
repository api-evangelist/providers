---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/great-question/plans/great-question-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/great-question-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.greatquestion.com/features/security
- group: design
  href: https://artifacts.apis.io/great-question/conformance/great-question-conformance.yml
  title: ''
  type: Conformance
  url: conformance/great-question-conformance.yml
- group: agent
  href: https://artifacts.apis.io/great-question/llms/great-question-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/great-question-llms.txt
- group: auth
  href: https://artifacts.apis.io/great-question/well-known/great-question-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/great-question-api-security.txt
- group: agent
  href: https://artifacts.apis.io/great-question/well-known/great-question-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/great-question-well-known.yml
- group: other
  href: https://artifacts.apis.io/great-question/hosts/great-question-hosts.yml
  title: ''
  type: Hosts
  url: hosts/great-question-hosts.yml
- group: other
  href: https://artifacts.apis.io/great-question/vendors/great-question-vendors.yml
  title: ''
  type: Vendors
  url: vendors/great-question-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greatquestion.com/about/terms
- group: auth
  title: ''
  type: Security
  url: https://www.greatquestion.com/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greatquestion.com/about/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greatquestion.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.greatquestion.com/blog
- group: auth
  href: https://artifacts.apis.io/great-question/security/great-question-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/great-question-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/great-question/security/great-question-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/great-question-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/great-question/security/great-question-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/great-question-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greatquestion.com/
coverage:
  checked: '2026-12-03'
  detail: Provider's website is a JavaScript‑rendered HTML site with no machine‑readable API specification discovered.
  evidence:
  - status: 200
    url: https://www.greatquestion.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Great Question provides an all-in-one UX research platform used by over 300 teams to recruit participants, run studies, and turn insights into product decisions. The platform enables user research, usability testing, and feedback collection, helping product teams build better experiences through data-driven insights and participant management.
image: https://www.greatquestion.com/logos/gq-logomark-white.svg
layout: provider
modified: '2026-12-02'
name: Great Question
nav: Providers
network: true
overview: 'Great Question is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include User Research, Platform, Participant Recruitment, and Feedback.


  Great Question''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Great Question Plans Pricing
  plan_count: 2
  slug: great-question-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/great-question/great-question-2026-12-08T213205.png
security:
- kind: domain-security
  name: Great Question Domain Security
  slug: great-question-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Great Question Vulnerability Disclosure
  slug: great-question-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Great Question Trust Center
  slug: great-question-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: great-question
tags:
- User Research
- Platform
- Participant Recruitment
- Feedback
website: https://www.greatquestion.com/
---
