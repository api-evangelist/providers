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
  href: https://artifacts.apis.io/jetstream/security/jetstream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jetstream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jetstream/security/jetstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetstream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetstream.security/
- group: company
  title: ''
  type: Blog
  url: https://jetstream.security/insights/
- group: operate
  title: ''
  type: Support
  url: https://jetstream.security/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jetstream.security/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jetstream.security/website-terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://jetstream.security/contact-us/
- group: commercial
  href: https://artifacts.apis.io/jetstream/terms/jetstream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jetstream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jetstream/privacy/jetstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jetstream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jetstream/compliance/jetstream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jetstream-compliance.yml
- group: other
  href: https://artifacts.apis.io/jetstream/eligibility/jetstream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jetstream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jetstream/data-license/jetstream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jetstream-data-license.yml
created: '2026-07-17'
description: 'Jetstream (jetstream.security) is a security-first AI governance platform for enterprises, backed by Redpoint Ventures. It helps organizations discover, control, and monitor AI systems at scale across five capabilities: AI Visibility (discovering and inventorying AI agents, models, tools, and workflows across environments), AI Design Control (documenting how agentic systems are assembled), Agentic Identity (binding human and AI identities to responsible owners), Runtime Governance (enforcing real-time behavioral compliance against approved designs), and AI FinOps Accountability (tracking usage and spend by model, agent, and workflow). The company positions governance as an accelerator for AI adoption, addressing shadow AI, cost control, accountability, and compliance. No public API, SDK, CLI, or developer portal is published as of this profile; the company pursues SOC 2, FedRAMP High, and DoD IL5 compliance.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jetstream.png
layout: provider
modified: '2026-07-19'
name: Jetstream
nav: Providers
network: true
overview: 'Jetstream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, AI Governance, AI Security, and AI Agents.


  Jetstream''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.32
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 0.0
  previous_composite: 16.3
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
screenshot: https://apis.io/screenshots/jetstream/jetstream-2026-07-25T223136.png
security:
- kind: domain-security
  name: Jetstream Domain Security
  slug: jetstream-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Jetstream Trust Center
  slug: jetstream-trust-center
  summary_line: SOC 2, FedRAMP High, DoD IL5
slug: jetstream
tags:
- Company
- Cybersecurity
- AI Governance
- AI Security
- AI Agents
- Runtime Governance
- Compliance
- FinOps
website: https://jetstream.security/
---
