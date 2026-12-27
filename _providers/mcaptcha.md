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
    cli: half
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mcaptcha.org
  baseurl_source: declared
  description: API for mCaptcha user registration, authentication, and account management.
  name: mCaptcha Guard API
  slug: mcaptcha-guard-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/mcaptcha/cli/mcaptcha-cli.yml
  title: ''
  type: CLI
  url: cli/mcaptcha-cli.yml
- group: design
  href: https://artifacts.apis.io/mcaptcha/conformance/mcaptcha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcaptcha-conformance.yml
- group: other
  href: https://artifacts.apis.io/mcaptcha/hosts/mcaptcha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcaptcha-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://mcaptcha.org/security
- group: auth
  href: https://artifacts.apis.io/mcaptcha/security/mcaptcha-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcaptcha-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcaptcha/security/mcaptcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcaptcha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcaptcha.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcaptcha.org/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://mcaptcha.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mcaptcha.org/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://mcaptcha.org/docs/webmasters/installing-captcha/
- group: operate
  title: ''
  type: Support
  url: https://mcaptcha.org/contact/
- group: company
  title: ''
  type: Blog
  url: https://mcaptcha.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mCaptcha
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcaptcha.org/privacy-policy/
- group: other
  href: https://artifacts.apis.io/mcaptcha/privacy/mcaptcha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcaptcha-privacy-policy.yml
created: '2026-10-28'
description: mCaptcha provides a proof‑of‑work based captcha system that is privacy‑focused, fully automated, and open source. It protects websites from automated abuse without tracking users, offering a silent, user‑friendly experience. The service includes drop‑in compatibility with reCAPTCHA and hCaptcha, extensive documentation, and client libraries under permissive licenses, while the core remains AGPL‑licensed.
image: https://mcaptcha.org/static/images/landing.jpg
layout: provider
modified: '2026-10-28'
name: mCaptcha
nav: Providers
network: true
overview: 'mCaptcha is listed with 1 API on the [APIs.io](https://apis.io/) network: Guard API. Tagged areas include Company, CAPTCHA, Privacy, Open Source, and PoW.


  mCaptcha''s developer surface includes CLI, documentation, API reference, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 30.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 32.3
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mcaptcha/mcaptcha-2026-11-03T135400.png
security:
- kind: domain-security
  name: mCaptcha Domain Security
  slug: mcaptcha-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: mCaptcha Vulnerability Disclosure
  slug: mcaptcha-vulnerability-disclosure
  summary_line: no policy recorded
slug: mcaptcha
tags:
- Company
- CAPTCHA
- Privacy
- Open Source
- PoW
- Security
website: https://mcaptcha.org/
---
