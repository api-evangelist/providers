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
  href: https://artifacts.apis.io/spirl/security/spirl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spirl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spirl/security/spirl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spirl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.defakto.security/
- group: company
  title: ''
  type: Blog
  url: https://www.defakto.security/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.defakto.security/demo/
- group: operate
  title: ''
  type: Support
  url: https://www.defakto.security/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.defakto.security/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.defakto.security/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.defakto.security/security/
- group: commercial
  href: https://artifacts.apis.io/spirl/terms/spirl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spirl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spirl/eligibility/spirl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spirl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spirl/ai-preferences/spirl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spirl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spirl/data-license/spirl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spirl-data-license.yml
created: '2026-07-17'
description: Spirl is a non-human identity and access management (IAM) startup that in 2025 rebranded to Defakto (defakto.security); spirl.com now redirects to the Defakto site. The company secures automated systems — workloads, services, CI/CD pipelines, Kubernetes, and AI agents — by replacing static secrets and hardcoded credentials with short-lived, cryptographically verifiable identities built on open workload-identity standards (SPIFFE/SPIRE style). Co-founded by Eli Nesterov (ex-ByteDance infrastructure) and Danny Oliveri, it targets the enterprise gap where organizations run millions of non-human identities protected only by static secrets. Defakto was named a 2025 Gartner Cool Vendor in Identity-First Security. It is a portfolio company of Bloomberg Beta. As of this profile the company publishes a marketing site, blog, and security page but no public developer API, OpenAPI specification, SDKs, CLI, or developer portal — access is via demo request, so there is no API surface to enrich
  at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spirl.png
layout: provider
modified: '2026-07-21'
name: Spirl
nav: Providers
network: true
overview: 'Spirl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Non-Human Identity, and Workload Identity.


  Spirl''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.9
  provenance: null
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
screenshot: https://apis.io/screenshots/spirl/spirl-2026-09-02T160527.png
security:
- kind: domain-security
  name: Spirl Domain Security
  slug: spirl-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spirl Vulnerability Disclosure
  slug: spirl-vulnerability-disclosure
  summary_line: no policy recorded
slug: spirl
tags:
- Company
- Security
- Identity
- Non-Human Identity
- Workload Identity
- SPIFFE
- Secrets Management
- Zero Trust
- CI/CD Security
- Kubernetes
- AI Agents
website: https://www.defakto.security/
---
