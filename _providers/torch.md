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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://torch.io
- group: company
  title: ''
  type: Blog
  url: https://torch.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.torch.io/
- group: start
  title: ''
  type: Login
  url: https://app.torch.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://torch.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://torch.io/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://torch.io/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/torch/security/torch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/torch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/torch/security/torch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torch-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/torch/terms/torch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/torch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/torch/privacy/torch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/torch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/torch/eligibility/torch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/torch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/torch/ai-preferences/torch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/torch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/torch/data-license/torch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/torch-data-license.yml
created: '2026-07-17'
description: Torch (Redfish Labs, Inc. dba Torch Leadership Labs) is a leadership development and executive coaching platform that pairs expert human coaches with AI to help mid-market and enterprise organizations grow leaders and navigate change. Its offerings include Change Coaching (leaders-turned-coaches trained in Torch's change approach), the Spark AI coaching agent (always-on AI guidance for practicing conversations and turning insight into progress), and Organizational Intelligence (real-time visibility into change patterns and people dynamics). Torch focuses on AI transformation, organizational restructuring, organizational resilience, and leadership growth, and counts Airbnb, Reddit, Tripadvisor, FICO, and Twitch among its customers. Torch is a SaaS product with SSO (SAML), Zoom, and Slack integrations but publishes no public developer API; this profile captures its public identity and security posture.
image: https://torch.io/images/milos/app/images/torch_meta_tag_2025.5bb0a0f09e75035c.png
layout: provider
modified: '2026-07-21'
name: Torch
nav: Providers
network: true
overview: 'Torch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Leadership Development, Executive Coaching, and Coaching.


  Torch''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 18.8
      score: 21.9
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/torch/torch-2026-09-02T163928.png
security:
- kind: domain-security
  name: Torch Domain Security
  slug: torch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Torch Vulnerability Disclosure
  slug: torch-vulnerability-disclosure
  summary_line: contact published
slug: torch
tags:
- Company
- Enterprise Saas
- Leadership Development
- Executive Coaching
- Coaching
- Learning and Development
- Talent Development
- AI Agents
- Organizational Change
- Human Resources
website: https://torch.io
---
