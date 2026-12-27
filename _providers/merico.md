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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Merico Devlake Webhooks
  slug: merico-devlake-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/merico/security/merico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.devinsight.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devlake.apache.org
- group: docs
  title: ''
  type: Documentation
  url: https://devlake.apache.org/docs/Overview/Introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://devlake.apache.org/docs/Overview/References
- group: start
  title: ''
  type: GettingStarted
  url: https://devlake.apache.org/docs/GettingStarted
- group: company
  title: ''
  type: Blog
  url: https://www.devinsight.ai/blog/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.devinsight.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.devinsight.ai/
- group: start
  title: ''
  type: Login
  url: https://cloud.devinsight.ai/?type=login
- group: operate
  title: ''
  type: Support
  url: https://www.devinsight.ai/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devinsight.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.devinsight.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/devlake
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.devinsight.ai/security-trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.devinsight.ai/security-trust
- group: design
  title: ''
  type: Webhooks
  url: https://devlake.apache.org/docs/Plugins/webhook/
- group: design
  href: https://artifacts.apis.io/merico/conformance/merico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merico-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/merico/terms/merico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merico/privacy/merico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merico/compliance/merico-compliance.yml
  title: ''
  type: Attestations
  url: compliance/merico-compliance.yml
- group: other
  href: https://artifacts.apis.io/merico/eligibility/merico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merico-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/merico/ai-preferences/merico-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/merico-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/merico/data-license/merico-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merico-data-license.yml
created: '2026-07-17'
description: Merico is a developer-analytics company behind DevInsight, an engineering intelligence platform that ingests data from DevOps tools like GitHub, GitLab, Jira, and Jenkins to surface DORA metrics, resource allocation, sprint planning insight, and customizable engineering dashboards. Merico is the original creator and primary maintainer of Apache DevLake, the open-source dev-data platform that powers DevInsight, exposing a self-hosted REST API and an inbound webhook connector for pushing DevOps data from tools without a dedicated plugin. The company operates a cloud SaaS at cloud.devinsight.ai and maintains SOC 1 Type II and SOC 2 Type II attestations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/merico.png
layout: provider
modified: '2026-07-20'
name: Merico
nav: Providers
network: true
overview: 'Merico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Engineering Intelligence, DevOps, and DORA Metrics.


  The Merico catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Merico''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 17 more developer resources.'
random_paper: 39
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 39.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 40.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merico/merico-2026-08-07T172554.png
security:
- kind: domain-security
  name: Merico Domain Security
  slug: merico-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Merico Trust Center
  slug: merico-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II
slug: merico
tags:
- Company
- Developer Tools
- Engineering Intelligence
- DevOps
- DORA Metrics
- Software Analytics
- Open Source
- Data Platform
- Technology
- Analytics
- Software Engineering
website: https://www.devinsight.ai
---
