---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: three_quarters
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mendral/plans/mendral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mendral-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mendral/security/mendral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mendral.com
- group: company
  title: ''
  type: Blog
  url: https://mendral.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mendral.com/api/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://mendral.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mendral.com
- group: start
  title: ''
  type: Login
  url: https://app.mendral.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mendral.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mendral.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://mendral.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mendral-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mendral.com
- group: auth
  title: ''
  type: Security
  url: https://mendral.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://mendral.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.mendral.com/
- group: build
  href: https://artifacts.apis.io/mendral/cli/mendral-cli.yml
  title: ''
  type: CLI
  url: cli/mendral-cli.yml
- group: build
  href: https://artifacts.apis.io/mendral/packages/mendral-packages.yml
  title: ''
  type: Packages
  url: packages/mendral-packages.yml
- group: design
  href: https://artifacts.apis.io/mendral/lifecycle/mendral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mendral-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/mendral/security/mendral-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mendral-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mendral/conformance/mendral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mendral-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/mendral/terms/mendral-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mendral-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mendral/privacy/mendral-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mendral-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mendral/compliance/mendral-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mendral-compliance.yml
- group: other
  href: https://artifacts.apis.io/mendral/eligibility/mendral-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mendral-eligibility.yml
created: '2026-07-17'
description: Mendral, Inc. is the AI DevOps Engineer — three always-on agents for security, reliability, and performance, plus custom automations for any DevOps work specific to your stack. Built by the team behind Docker and Dagger (founders Sam Alba and Andrea Luzzardi), Mendral installs as a GitHub App and reads your CI/CD logs to review dependency PRs, pin safe package versions, surface exploitable CVEs, diagnose CI failures, fix flaky tests, and cut build times. It integrates with GitHub Actions, AWS, Google Cloud, Datadog, and Sentry, and ships a command-line client for browsing and triaging insights from the terminal or a coding agent. Y Combinator Winter 2026; based in San Francisco.
image: https://mendral.com/og?title=Mendral
layout: provider
modified: '2026-07-20'
name: Mendral
nav: Providers
network: true
overview: 'Mendral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, CI/CD, Security, and Artificial Intelligence.


  Mendral''s developer surface includes engineering blog, pricing, signup flow, support, CLI, and 20 more developer resources.'
plans:
- name: Mendral Plans Pricing
  plan_count: 1
  slug: mendral-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 67.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mendral/mendral-2026-08-07T172517.png
security:
- kind: domain-security
  name: Mendral Domain Security
  slug: mendral-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mendral Vulnerability Disclosure
  slug: mendral-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Mendral Trust Center
  slug: mendral-trust-center
  summary_line: SOC 2 Type II
slug: mendral
tags:
- Company
- DevOps
- CI/CD
- Security
- Artificial Intelligence
- Platform Engineering
- Automation
- Developer Tools
website: https://mendral.com
---
