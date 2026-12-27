---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.v-comply.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.v-comply.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.v-comply.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.v-comply.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.v-comply.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.v-comply.com/termsofservice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.v-comply.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.v-comply.com/start-free-trial/
- group: start
  title: ''
  type: Login
  url: https://app.v-comply.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vcomply
- group: agent
  href: https://artifacts.apis.io/vcomply/llms/vcomply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vcomply-llms.txt
- group: agent
  href: https://artifacts.apis.io/vcomply/well-known/vcomply-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vcomply-well-known.yml
- group: build
  href: https://artifacts.apis.io/vcomply/packages/vcomply-packages.yml
  title: ''
  type: Packages
  url: packages/vcomply-packages.yml
- group: operate
  href: https://artifacts.apis.io/vcomply/changelog/vcomply-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vcomply-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vcomply/security/vcomply-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vcomply-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.v-comply.com/security/
- group: auth
  href: https://artifacts.apis.io/vcomply/security/vcomply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcomply-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vcomply/terms/vcomply-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vcomply-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vcomply/privacy/vcomply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vcomply-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vcomply/compliance/vcomply-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vcomply-compliance.yml
- group: other
  href: https://artifacts.apis.io/vcomply/eligibility/vcomply-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vcomply-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vcomply/data-license/vcomply-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vcomply-data-license.yml
created: '2026-07-17'
description: VComply is a cloud-based Governance, Risk, and Compliance (GRC) platform that helps organizations streamline compliance, risk, policy, audit, and incident management. Its modules span ComplianceOps, RiskOps, PolicyOps, and CaseOps, with AI-powered policy generation and regulatory update monitoring, serving 500+ compliance teams across financial services, healthcare, higher education, and manufacturing. VComply publishes no public API or developer program; its integration surface is packaged connectors (e.g. Microsoft 365) and official mobile apps.
image: https://www.v-comply.com/wp-content/uploads/2023/08/vcomply-graph.png
layout: provider
modified: '2026-10-06'
name: VComply
nav: Providers
network: true
overview: 'VComply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, GRC, Compliance, and Risk Management.


  VComply''s developer surface includes pricing, engineering blog, support, signup flow, changelog, and 17 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 22.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vcomply/vcomply-2026-09-02T165530.png
security:
- kind: domain-security
  name: VComply Domain Security
  slug: vcomply-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: VComply Trust Center
  slug: vcomply-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA
slug: vcomply
tags:
- Company
- Enterprise
- GRC
- Compliance
- Risk Management
- Policy Management
- Audit
- Incident Management
- Software-as-a-Service
website: https://www.v-comply.com/
---
