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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://pulselabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://pulselabs.gitbook.io/pulse-labs/
- group: start
  title: ''
  type: GettingStarted
  url: https://pulselabs.gitbook.io/pulse-labs/getting-started/readme
- group: company
  title: ''
  type: Blog
  url: https://iq.pulselabs.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://iq.pulselabs.ai/rss/
- group: start
  title: ''
  type: SignUp
  url: https://auth.pulselabs.ai/
- group: operate
  title: ''
  type: Support
  url: https://pulselabs.ai/contact-us0f5ece49
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulselabs.gitbook.io/pulse-labs/settings/privacy-policy-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://pulselabs.ai/enterprise
- group: design
  href: https://artifacts.apis.io/pulse-labs/conformance/pulse-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pulse-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pulse-labs/llms/pulse-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulse-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/pulse-labs/security/pulse-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulse-labs-domain-security.yml
- group: other
  href: https://artifacts.apis.io/pulse-labs/privacy/pulse-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pulse-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pulse-labs/compliance/pulse-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pulse-labs-compliance.yml
created: '2026-07-17'
description: Pulse Labs is an AI-powered user experience research platform, founded in 2017, that helps product, design, and UX research teams gather and analyze real-world user feedback. The platform combines surveys, moderated and unmoderated interviews, task-based evaluations across web, mobile, smart devices, and automotive, and naturalistic observations, alongside its FlightRecorder SDK for embedded in-app feedback and session replay on iOS, Android, Web, React, and Flutter. Participant recruiting is powered by the proprietary Pulse Voices panel. Backed by Google, Amazon, Bezos Expeditions, Techstars, and Madrona Ventures, Pulse Labs emphasizes privacy, ethical AI, and enterprise-grade security including ISO 27001 certification and GDPR compliance. Pulse Labs does not currently publish a public REST API or OpenAPI; its developer-facing surface is the FlightRecorder embedded SDK and GitBook product documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pulse-labs.png
layout: provider
modified: '2026-07-20'
name: Pulse Labs
nav: Providers
network: true
overview: 'Pulse Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, User Research, UX, Product, and Surveys.


  Pulse Labs'' developer surface includes documentation, getting-started guide, engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pulse-labs/pulse-labs-2026-09-02T152322.png
security:
- kind: domain-security
  name: Pulse Labs Domain Security
  slug: pulse-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pulse-labs
tags:
- Company
- User Research
- UX
- Product
- Surveys
- Feedback
- SDK
- Design
- Artificial Intelligence
website: https://pulselabs.ai/
---
