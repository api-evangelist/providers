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
api_count: 1
apis:
- description: RESTful Poka API for building integrations with third-party manufacturing and enterprise systems, plus SCIM for automated user provisioning. Developer/API documentation is delivered per-tenant (behind
  name: Poka API
  slug: poka-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.poka.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.poka.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.poka.io/en/how-to-get-started
- group: start
  title: ''
  type: SignUp
  url: https://www.poka.io/en/book-a-demo
- group: operate
  title: ''
  type: Support
  url: https://www.poka.io/en/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.poka.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poka.io/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pokastatus.io/
- group: auth
  title: ''
  type: Security
  url: https://www.poka.io/en/security-privacy-compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.poka.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poka.io/en/website-terms-and-conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/45914112
- group: design
  href: https://artifacts.apis.io/poka/lifecycle/poka-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poka-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poka/conformance/poka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poka-conformance.yml
- group: auth
  href: https://artifacts.apis.io/poka/security/poka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poka-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/poka/well-known/poka-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poka-well-known.yml
- group: agent
  href: https://artifacts.apis.io/poka/llms/poka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poka-llms.txt
- group: commercial
  href: https://artifacts.apis.io/poka/terms/poka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poka/privacy/poka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poka/compliance/poka-compliance.yml
  title: ''
  type: Attestations
  url: compliance/poka-compliance.yml
- group: other
  href: https://artifacts.apis.io/poka/eligibility/poka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poka/ai-preferences/poka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poka-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/poka/data-license/poka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poka-data-license.yml
created: '2026-07-17'
description: Poka is a manufacturing-focused connected worker platform that helps industrial and frontline teams standardize work execution across learning, daily management, and operations. It combines digital work instructions, on-the-job training, skills management, and factory-floor knowledge sharing with embedded Industrial AI. Poka exposes a RESTful Poka API for building integrations with third-party systems (MES, CMMS, LMS, QMS, ERP, BI), SCIM for automated user provisioning from identity providers, the Poka Automate iPaaS, and a Poka Data Lake for BI/reporting. Poka is part of IFS and runs regionally in the US, Canada, and EU.
image: https://pokaio.s3.ca-central-1.amazonaws.com/transforms/_1200x630_crop_center-center_82_none/OG.jpg
layout: provider
modified: '2026-07-20'
name: Poka
nav: Providers
network: true
overview: 'Poka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Connected Worker, Frontline Operations, and Industrial.


  Poka''s developer surface includes getting-started guide, signup flow, support, engineering blog, pricing, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 19.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poka/poka-2026-09-02T151636.png
security:
- kind: domain-security
  name: Poka Domain Security
  slug: poka-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Poka Trust Center
  slug: poka-trust-center
  summary_line: trust center published
slug: poka
tags:
- Company
- Manufacturing
- Connected Worker
- Frontline Operations
- Industrial
- Workforce Training
- Integration
- Software-as-a-Service
website: https://www.poka.io
---
