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
  href: https://artifacts.apis.io/convey/security/convey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convey.dev/
- group: company
  title: ''
  type: Blog
  url: https://convey.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://convey.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convey.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convey.dev/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.convey.dev/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.convey.dev/
- group: commercial
  href: https://artifacts.apis.io/convey/terms/convey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convey/privacy/convey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convey/compliance/convey-compliance.yml
  title: ''
  type: Attestations
  url: compliance/convey-compliance.yml
- group: other
  href: https://artifacts.apis.io/convey/eligibility/convey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convey/ai-preferences/convey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convey/data-license/convey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convey-data-license.yml
created: '2026-07-17'
description: Convey is an enterprise AI platform for building and running autonomous "digital teammates" — AI workers that non-technical operators train by describing a workflow or sharing their screen, after which the teammate runs business processes end to end across existing enterprise systems (Salesforce, NetSuite, ad operations, reporting) with role-based access, isolated agent identities, dedicated credentials, audit logs, and escalation to a human on high-stakes decisions. Founded by former DoorDash and project44 engineers, Convey raised a $38M Series A led by Andreessen Horowitz in June 2026 (with Khosla Ventures and Pear VC) and reports 1.1M+ hours of work completed for customers including NBCUniversal, TelevisaUnivision, Unity, and Samsara. The platform is SOC 2 Type II and HIPAA compliant. Convey is an enterprise, contact-sales product with no public developer API or documentation surface as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convey.png
layout: provider
modified: '2026-07-18'
name: Convey
nav: Providers
network: true
overview: 'Convey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Enterprise.


  Convey''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convey/convey-2026-08-07T180115.png
security:
- kind: domain-security
  name: Convey Domain Security
  slug: convey-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Convey Trust Center
  slug: convey-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: convey
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Enterprise
- Workflow Automation
- Digital Workers
website: https://convey.dev/
---
