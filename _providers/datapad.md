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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/datapad/plans/datapad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datapad-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/datapad/security/datapad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datapad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datapad/security/datapad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datapad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datapad/security/datapad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datapad-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://datapad.io/security
- group: company
  title: ''
  type: Website
  url: https://datapad.io
- group: docs
  title: ''
  type: Documentation
  url: https://datapad.io/docs
- group: company
  title: ''
  type: Blog
  url: https://datapad.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://datapad.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.datapad.io
- group: start
  title: ''
  type: Login
  url: https://app.datapad.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datapad.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datapad.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@datapad.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datapad
- group: build
  title: ''
  type: Integrations
  url: https://datapad.io/integrations
- group: auth
  title: ''
  type: Compliance
  url: https://datapad.io/security
- group: design
  href: https://artifacts.apis.io/datapad/conformance/datapad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datapad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datapad/llms/datapad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datapad-llms.txt
- group: commercial
  href: https://artifacts.apis.io/datapad/terms/datapad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datapad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datapad/privacy/datapad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datapad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datapad/compliance/datapad-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datapad-compliance.yml
- group: other
  href: https://artifacts.apis.io/datapad/eligibility/datapad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datapad-eligibility.yml
created: '2026-07-17'
description: Datapad is an autonomous AI data analyst platform that lets business teams analyze their data by asking questions in natural language. It connects to 50+ data sources — SQL databases, BigQuery, Snowflake, Google Ads, Facebook Ads, Shopify, HubSpot and more — and uses Text2SQL and Python code generation (powered by models such as Claude and ChatGPT) to turn questions into queries, dashboards, and insights, with a Slack bot for conversational analytics. Datapad is a San Francisco company backed by a16z. It is an end-user SaaS product and does not currently publish a public developer REST/GraphQL API, SDKs, or webhook surface; this profile captures its identity, security, and compliance posture.
image: https://datapad.io/images/og-image.png
layout: provider
modified: '2026-07-18'
name: Datapad
nav: Providers
network: true
overview: 'Datapad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Artificial Intelligence, Data, and Business Intelligence.


  Datapad''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 18 more developer resources.'
plans:
- name: Datapad Plans Pricing
  plan_count: 4
  slug: datapad-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 32.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datapad/datapad-2026-07-25T211346.png
security:
- kind: domain-security
  name: Datapad Domain Security
  slug: datapad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Datapad Vulnerability Disclosure
  slug: datapad-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Datapad Trust Center
  slug: datapad-trust-center
  summary_line: SOC 2, GDPR
slug: datapad
tags:
- Company
- Analytics
- Artificial Intelligence
- Data
- Business Intelligence
- Natural-Language
- Dashboards
- Software-as-a-Service
website: https://datapad.io
---
