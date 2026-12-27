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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.betterup.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.betterup.com
- group: company
  title: ''
  type: Blog
  url: https://www.betterup.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.betterup.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.betterup.co/users/sign_in
- group: start
  title: ''
  type: Login
  url: https://app.betterup.co/users/sign_in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.betterup.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.betterup.com/enterprise-software-as-a-service-agreement
- group: auth
  href: https://artifacts.apis.io/betterup/security/betterup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/betterup-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.betterup.com/trust-and-security
- group: auth
  href: https://artifacts.apis.io/betterup/security/betterup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/betterup/llms/betterup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betterup-llms.txt
- group: other
  href: https://artifacts.apis.io/betterup/compliance/betterup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/betterup-compliance.yml
created: '2026-07-17'
description: 'BetterUp is an enterprise Human Transformation Platform that combines human and AI-powered coaching, grounded in behavioral science and enterprise data, to help organizations develop leaders, managers, and their broader workforce. Founded by Alexi Robichaux, BetterUp serves 750+ enterprise customers including Google, Salesforce, Moderna, and Workday, with a network of 4,000+ coaches across 70+ countries. The platform delivers leadership development, manager effectiveness, AI coaching, and workforce resilience programs. BetterUp is HR-tech / organizational-development software and exposes no public developer API; platform integration is delivered through packaged enterprise connectors (Workday, Salesforce, Slack, Microsoft Viva, SAP SuccessFactors, Degreed) plus HRIS and SSO provisioning. Sector: hr-tech.'
image: https://logo.clearbit.com/betterup.com
layout: provider
modified: '2026-10-06'
name: BetterUp
nav: Providers
network: true
overview: 'BetterUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Coaching, Leadership Development, and Professional Development.


  BetterUp''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 15.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterup/betterup-2026-07-25T202815.png
security:
- kind: domain-security
  name: BetterUp Domain Security
  slug: betterup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BetterUp Trust Center
  slug: betterup-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, ISO/IEC 42001:2023, FedRAMP, GovRAMP, GDPR, CCPA, PIPEDA, EU-US Data Privacy Framework
slug: betterup
tags:
- Company
- Human Resources
- Coaching
- Leadership Development
- Professional Development
- Employee Experience
- Enterprise Software
- Artificial Intelligence
website: https://www.betterup.com
---
