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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/very-good-ventures/cli/very-good-ventures-cli.yml
  title: ''
  type: CLI
  url: cli/very-good-ventures-cli.yml
- group: operate
  href: https://artifacts.apis.io/very-good-ventures/changelog/very-good-ventures-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/very-good-ventures-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://verygood.ventures/security-and-ip/
- group: auth
  href: https://artifacts.apis.io/very-good-ventures/security/very-good-ventures-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/very-good-ventures-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/very-good-ventures/llms/very-good-ventures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/very-good-ventures-llms.txt
- group: agent
  href: https://artifacts.apis.io/very-good-ventures/mcp/very-good-ventures-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/very-good-ventures-mcp.yml
- group: auth
  href: https://artifacts.apis.io/very-good-ventures/well-known/very-good-ventures-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/very-good-ventures-security.txt
- group: agent
  href: https://artifacts.apis.io/very-good-ventures/well-known/very-good-ventures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/very-good-ventures-well-known.yml
- group: other
  href: https://artifacts.apis.io/very-good-ventures/hosts/very-good-ventures-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/very-good-ventures-hosts.yml
- group: other
  href: https://artifacts.apis.io/very-good-ventures/vendors/very-good-ventures-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/very-good-ventures-vendors.yml
- group: build
  href: https://artifacts.apis.io/very-good-ventures/packages/very-good-ventures-packages.yml
  title: ''
  type: SDKs
  url: packages/very-good-ventures-packages.yml
- group: build
  href: https://artifacts.apis.io/very-good-ventures/packages/very-good-ventures-packages.yml
  title: ''
  type: Packages
  url: packages/very-good-ventures-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://verygood.ventures/playground/
- group: company
  title: ''
  type: Newsroom
  url: https://verygood.ventures/press/
- group: auth
  href: https://artifacts.apis.io/very-good-ventures/security/very-good-ventures-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/very-good-ventures-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/very-good-ventures/security/very-good-ventures-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/very-good-ventures-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/very-good-ventures/security/very-good-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/very-good-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verygood.ventures/
- group: company
  title: ''
  type: About
  url: https://verygood.ventures/about-us/
- group: company
  title: ''
  type: Blog
  url: https://verygood.ventures/blog/
- group: company
  title: ''
  type: BlogFeed
  url: https://verygood.ventures/blog/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://verygood.ventures/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://verygood.ventures/careers/
- group: other
  title: ''
  type: Services
  url: https://verygood.ventures/our-services/
- group: other
  title: ''
  type: OpenSource
  url: https://verygood.ventures/resources/open-source-packages/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VeryGoodOpenSource
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/20289303
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/very-good-ventures/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VGVentures
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-24'
description: Very Good Ventures (VGV) is a Flutter and GenUI app development agency that builds high-performance apps for mobile, web and desktop for clients such as Google, Nubank and Betterment. It offers application development, Flutter enablement, migration and code assessment, agentic AI and AI enablement services, and maintains the Very Good Open Source organization of Flutter and Dart packages and tools. Offices in New York City and Chicago; venture-backed and listed on Nasdaq Private Market.
image: https://verygood.ventures/assets/images/shared/og-default.png
layout: provider
mcp_servers:
- description: Very Good Ventures ships an MCP server inside its open-source Very Good CLI (very_good_cli, VeryGoodOpenSource). Started locally with `very_good mcp`, it communicates over stdio using JSON-RPC 2.0 and
  name: Very Good CLI MCP Server
  slug: very-good-cli-mcp-server
modified: '2026-12-24'
name: Very Good Ventures
nav: Providers
network: true
overview: 'Very Good Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flutter, Dart, Mobile Development, and Agency.


  Very Good Ventures'' developer surface includes CLI, changelog, sandbox, engineering blog, support, and 25 more developer resources.'
plans:
- name: Very Good Ventures Plans Pricing
  plan_count: 0
  slug: very-good-ventures-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Very Good Ventures Rate Limits
  slug: very-good-ventures-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 17.9
      score: 26.4
      weight: 0.15
    base: 20.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Very Good Ventures Domain Security
  slug: very-good-ventures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Very Good Ventures Vulnerability Disclosure
  slug: very-good-ventures-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Very Good Ventures Trust Center
  slug: very-good-ventures-trust-center
  summary_line: SOC 2
slug: very-good-ventures
tags:
- Company
- Flutter
- Dart
- Mobile Development
- Agency
- Open Source
- Generative AI
- Consulting
website: https://verygood.ventures/
---
