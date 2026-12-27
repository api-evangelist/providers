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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://synd.io/
- group: company
  title: ''
  type: Blog
  url: https://synd.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://synd.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synd.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syndio
- group: auth
  href: https://artifacts.apis.io/syndio/security/syndio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/syndio-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.synd.io/
- group: auth
  href: https://artifacts.apis.io/syndio/security/syndio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syndio-domain-security.yml
- group: build
  href: https://artifacts.apis.io/syndio/packages/syndio-packages.yml
  title: ''
  type: Packages
  url: packages/syndio-packages.yml
- group: build
  href: https://artifacts.apis.io/syndio/cli/syndio-cli.yml
  title: ''
  type: CLI
  url: cli/syndio-cli.yml
- group: other
  href: https://artifacts.apis.io/syndio/privacy/syndio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syndio-privacy-policy.yml
created: '2026-07-17'
description: Syndio is an enterprise workplace-equity and compensation-governance software company. Its AI-assisted platform helps large organizations make defensible, compliant pay decisions at scale, spanning offers, promotions, merit cycles, and pay-equity/pay-transparency compliance (including EU Pay Transparency Directive requirements). The platform is organized into Essentials (foundations for aligned, compliant pay decisions), Decisions (real-time guidance during pay decision-making), and Predict (forward-looking workforce intelligence), all powered by the domain-specific Syndi AI. Syndio reports governing more than $1T in pay decisions for 350+ global enterprises. It is delivered as a closed enterprise SaaS accessed via the app with OAuth 2 / SSO; there is no public self-serve developer API, developer portal, or OpenAPI definition. First-party developer-facing surfaces are limited to the syndioctl command-line tool and a public GitHub organization. Surfaced as a portfolio company
  of Bessemer Venture Partners.
image: https://synd.io/wp-content/uploads/2026/05/Syndio-Featured-Homepage.png
layout: provider
modified: '2026-07-21'
name: Syndio
nav: Providers
network: true
overview: 'Syndio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pay Equity, Compensation, Workplace Equity, and HR Technology.


  Syndio''s developer surface includes engineering blog, support, CLI, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syndio/syndio-2026-09-02T161500.png
security:
- kind: domain-security
  name: Syndio Domain Security
  slug: syndio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Syndio Trust Center
  slug: syndio-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: syndio
tags:
- Company
- Pay Equity
- Compensation
- Workplace Equity
- HR Technology
- Compliance
- Analytics
- Enterprise Software
website: https://synd.io/
---
