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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.fixify.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fixify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fixify.com/it-automation-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixify.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixify.com/msa
- group: start
  title: ''
  type: Login
  url: https://app.fixify.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fixify.com/
- group: design
  href: https://artifacts.apis.io/fixify/lifecycle/fixify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixify-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fixify/security/fixify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fixify-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.fixify.com/
- group: design
  href: https://artifacts.apis.io/fixify/conformance/fixify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixify-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fixify/security/fixify-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fixify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixify/security/fixify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixify/security/fixify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fixify/terms/fixify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fixify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fixify/eligibility/fixify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fixify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fixify/ai-preferences/fixify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fixify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fixify/data-license/fixify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fixify-data-license.yml
created: '2026-07-17'
description: Fixify is an AI-native IT help desk automation platform that resolves tier-1 IT support requests and workflows on behalf of internal IT teams and MSPs. It builds AI-generated playbooks from a customer's existing tech stack and executes dynamic automations across chat surfaces (Slack, Teams, email) and ITSM systems such as ServiceNow, Jira, Freshworks, ManageEngine, HaloPSA, and HappyFox, covering 40+ common IT use cases while providing metrics, SLA tracking, and audit trails. Fixify is backed by Scale Venture Partners. This profile was surfaced from the VC portfolio graph and enriched by the API Evangelist pipeline; at the time of enrichment Fixify ships no public developer API, so this record captures the company identity plus its security, trust, and operational-transparency surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fixify.png
layout: provider
modified: '2026-07-19'
name: Fixify
nav: Providers
network: true
overview: 'Fixify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, ITSM, Help Desk, and IT Automation.


  Fixify''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixify/fixify-2026-07-25T214654.png
security:
- kind: domain-security
  name: Fixify Domain Security
  slug: fixify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fixify Vulnerability Disclosure
  slug: fixify-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Fixify Trust Center
  slug: fixify-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 42001:2023, HIPAA, PCI DSS, NIST CSF, GDPR, CCPA
slug: fixify
tags:
- Company
- Infrastructure
- ITSM
- Help Desk
- IT Automation
- Artificial Intelligence
- Support
- Software-as-a-Service
website: https://www.fixify.com/
---
