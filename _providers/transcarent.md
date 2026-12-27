---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  title: ''
  type: Pricing
  url: https://transcarent.com/health-plans
- group: commercial
  href: https://artifacts.apis.io/transcarent/plans/transcarent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcarent-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://transcarent.com/
- group: company
  title: ''
  type: Blog
  url: https://transcarent.com/blog
- group: operate
  title: ''
  type: Support
  url: https://transcarent.com/resources-supporthub
- group: start
  title: ''
  type: Login
  url: https://webapp.transcarent.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcarent.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcarent.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transcarent
- group: operate
  title: ''
  type: StatusPage
  url: https://status.transcarent.com/
- group: auth
  href: https://artifacts.apis.io/transcarent/security/transcarent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcarent-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/transcarent/terms/transcarent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcarent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcarent/privacy/transcarent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcarent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcarent/eligibility/transcarent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcarent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transcarent/ai-preferences/transcarent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transcarent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/transcarent/data-license/transcarent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transcarent-data-license.yml
created: '2026-07-17'
description: Transcarent is a health and care experience company serving self-insured employers, health plans, and government and labor union clients. Its consumer-facing platform, WayFinding, combines generative AI agents with instant access to human health guides and clinicians to deliver benefits navigation, clinical guidance, virtual primary and specialty care, pharmacy care, surgery care, cancer care, weight-health programs, and 2nd.MD second opinions in a single experience. The platform is built on an API-first, cloud-native architecture with pre-built HL7 FHIR and EDI connectors that integrate with existing eligibility files and medical, pharmacy, and point-solution benefits. Transcarent exposes these integrations to enterprise partners rather than through a public self-serve developer API or documentation portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transcarent.png
layout: provider
modified: '2026-07-21'
name: Transcarent
nav: Providers
network: true
overview: 'Transcarent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Benefits Navigation.


  Transcarent''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: Transcarent Plans Pricing
  plan_count: 0
  slug: transcarent-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transcarent/transcarent-2026-09-02T164118.png
security:
- kind: domain-security
  name: Transcarent Domain Security
  slug: transcarent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcarent
tags:
- Company
- Health
- Healthcare
- Digital Health
- Benefits Navigation
- Care Navigation
- Virtual Care
- Artificial Intelligence
- Health Benefits
website: https://transcarent.com/
---
