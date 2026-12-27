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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/wisq/security/wisq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wisq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wisq/security/wisq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisq-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wisq.com/
- group: company
  title: ''
  type: Website
  url: https://wisq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wisq.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://wisq.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.wisq.com
- group: start
  title: ''
  type: SignUp
  url: https://wisq.com/demo/schedule
- group: other
  href: https://artifacts.apis.io/wisq/privacy/wisq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wisq-privacy-policy.yml
created: '2026-07-17'
description: Wisq is an AI platform for human resources that automates HR service management, HR operations, and employee relations. Its conversational AI HR agent, Harper, answers employee requests across chat, email, Slack, Teams, SMS, and mobile, while its proprietary HR Language Model (HRLM) provides HR-specific reasoning, aiming to resolve the majority of routine HR cases without a human in the loop. Founded by Jim Barnett and Chih-Po Wen (formerly of Glint), Wisq is backed by Norwest Venture Partners, Shasta Ventures, and True Ventures. Wisq operates a private, login-gated product and publishes no public developer API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wisq.png
layout: provider
modified: '2026-07-21'
name: Wisq
nav: Providers
network: true
overview: 'Wisq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Artificial Intelligence, HR Automation, and AI Agents.


  Wisq''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 18.8
      score: 10.9
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wisq/wisq-2026-09-02T170844.png
security:
- kind: domain-security
  name: Wisq Domain Security
  slug: wisq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wisq Trust Center
  slug: wisq-trust-center
  summary_line: SOC 2, GDPR
slug: wisq
tags:
- Company
- Human Resources
- Artificial Intelligence
- HR Automation
- AI Agents
- Employee Experience
- Software-as-a-Service
website: https://wisq.com
---
