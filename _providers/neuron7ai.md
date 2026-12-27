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
- group: auth
  href: https://artifacts.apis.io/neuron7ai/security/neuron7ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neuron7ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neuron7ai/security/neuron7ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuron7ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.neuron7.ai/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/neuron7ai/security/neuron7ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuron7ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neuron7.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.neuron7.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.neuron7.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.neuron7.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neuron7.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neuron7.ai/terms
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neuron7.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neuron7-ai/
- group: commercial
  href: https://artifacts.apis.io/neuron7ai/terms/neuron7ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neuron7ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neuron7ai/privacy/neuron7ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neuron7ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neuron7ai/eligibility/neuron7ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neuron7ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/neuron7ai/ai-preferences/neuron7ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/neuron7ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/neuron7ai/data-license/neuron7ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neuron7ai-data-license.yml
created: '2026-07-17'
description: Neuron7.ai is an AI service intelligence company whose Service Decision Platform deploys autonomous AI agents for field service, technical support, and customer care. The platform learns from an organization's toughest service challenges, captures and reuses expert tribal knowledge, recommends step-by-step resolutions, and pre-empts equipment failures before they reach customers. Neuron7 integrates with existing CRM, CX, and field service management systems to help technicians and support teams resolve issues faster, prevent downtime, and raise first-time-fix rates. The company is backed by Battery Ventures. Neuron7 exposes no public developer API surface; this profile captures its public web, security, and compliance footprint.
image: https://cdn.prod.website-files.com/69248bab2c70be8eea76d81c/6a0b423632e4738657293685_668ee1ea33bce8a0d6110c3c_Logo.svg
layout: provider
modified: '2026-07-20'
name: Neuron7.ai
nav: Providers
network: true
overview: 'Neuron7.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Field Service Management, Technical Support, and Customer Care.


  Neuron7.ai''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuron7ai/neuron7ai-2026-08-07T185037.png
security:
- kind: domain-security
  name: Neuron7.ai Domain Security
  slug: neuron7ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Neuron7.ai Vulnerability Disclosure
  slug: neuron7ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Neuron7.ai Trust Center
  slug: neuron7ai-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: neuron7ai
tags:
- Company
- AI Agents
- Field Service Management
- Technical Support
- Customer Care
- Service Intelligence
- Knowledge Management
website: https://www.neuron7.ai/
---
