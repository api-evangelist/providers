---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Aftershoot does not expose a public web API; documentation is limited to support articles.
  name: Aftershoot API
  slug: aftershoot-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/aftershoot/packages/aftershoot-packages.yml
  title: ''
  type: SDKs
  url: packages/aftershoot-packages.yml
- group: build
  href: https://artifacts.apis.io/aftershoot/packages/aftershoot-packages.yml
  title: ''
  type: Packages
  url: packages/aftershoot-packages.yml
- group: operate
  href: https://artifacts.apis.io/aftershoot/changelog/aftershoot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aftershoot-changelog.yml
- group: agent
  href: https://artifacts.apis.io/aftershoot/llms/aftershoot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aftershoot-llms.txt
- group: auth
  href: https://artifacts.apis.io/aftershoot/well-known/aftershoot-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aftershoot-support-security.txt
- group: agent
  href: https://artifacts.apis.io/aftershoot/well-known/aftershoot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aftershoot-well-known.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/hosts/aftershoot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aftershoot-hosts.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/vendors/aftershoot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aftershoot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aftershoot.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aftershoot.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.aftershoot.com/en/articles/7053540-getting-started-with-aftershoot-edits
- group: commercial
  href: https://artifacts.apis.io/aftershoot/plans/aftershoot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aftershoot-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aftershoot/security/aftershoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aftershoot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aftershoot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.aftershoot.com/en/
- group: operate
  title: ''
  type: Support
  url: https://aftershoot.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aftershoot.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://aftershoot.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://account.aftershoot.com/auth?signup=true
- group: start
  title: ''
  type: Login
  url: https://account.aftershoot.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://account.aftershoot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aftershoot.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aftershoot.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aftershootco
- group: operate
  title: ''
  type: Roadmap
  url: https://aftershoot.com/roadmap-2026/
- group: commercial
  href: https://artifacts.apis.io/aftershoot/terms/aftershoot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aftershoot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/privacy/aftershoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aftershoot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/eligibility/aftershoot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aftershoot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aftershoot/ai-preferences/aftershoot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aftershoot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aftershoot/data-license/aftershoot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aftershoot-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Support site renders via JavaScript, preventing machine-readable API discovery.
  evidence:
  - status: 200
    url: https://support.aftershoot.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Aftershoot is a Techstars‑backed company that builds desktop AI‑powered software for professional photographers, automating the post‑shoot workflow. Its applications intelligently cull large photo sets by detecting duplicates, blinks, blur, and composition to select the best frames. The platform then applies personalized AI editing that learns a photographer’s style, performs AI retouching, and provides tools for building client galleries and selections. Aftershoot integrates with Adobe Lightroom Classic and Capture One, running locally on macOS and Windows. While the product offers powerful on‑device capabilities, there is no public web API, developer portal, or OpenAPI surface; the underlying codebase includes internal Rust and Kotlin tooling hosted on GitHub.
image: https://aftershoot.com/wp-content/uploads/2025/10/Meta-Image-about-us.webp
layout: provider
modified: '2026-07-17'
name: AfterShoot
nav: Providers
network: true
overview: 'AfterShoot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photography, Artificial Intelligence, Machine Learning, and Image Processing.


  AfterShoot''s developer surface includes changelog, getting-started guide, documentation, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: AfterShoot Plans Pricing
  plan_count: 4
  slug: aftershoot-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 34.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 33.3
  previous_composite: 34.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aftershoot/aftershoot-2026-07-25T181747.png
security:
- kind: domain-security
  name: AfterShoot Domain Security
  slug: aftershoot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aftershoot
tags:
- Company
- Photography
- Artificial Intelligence
- Machine Learning
- Image Processing
- Photo Culling
- Photo Editing
- Retouching
- Desktop Software
- Creative Tools
website: https://aftershoot.com/
---
