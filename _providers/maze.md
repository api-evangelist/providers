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
  title: ''
  type: Security
  url: https://maze.co/disclosure/
- group: auth
  href: https://artifacts.apis.io/maze/security/maze-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maze-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maze/security/maze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maze.co
- group: other
  title: ''
  type: Platform
  url: https://maze.co/platform/
- group: commercial
  title: ''
  type: Pricing
  url: https://maze.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.maze.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.maze.co/login
- group: operate
  title: ''
  type: Support
  url: https://help.maze.co/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.maze.co/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://maze.co/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maze.co/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maze.co/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://maze.co/integrations/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maze.co/
- group: auth
  href: https://artifacts.apis.io/maze/well-known/maze-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maze-security.txt
- group: agent
  href: https://artifacts.apis.io/maze/well-known/maze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maze-well-known.yml
- group: design
  href: https://artifacts.apis.io/maze/lifecycle/maze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maze-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maze/conformance/maze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maze-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://maze.co/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://maze.co/security/
- group: commercial
  href: https://artifacts.apis.io/maze/terms/maze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maze/privacy/maze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maze/compliance/maze-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maze-compliance.yml
- group: other
  href: https://artifacts.apis.io/maze/eligibility/maze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maze-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maze/ai-preferences/maze-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maze-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maze/data-license/maze-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maze-data-license.yml
created: '2026-07-17'
description: Maze is a continuous product-discovery and user-research platform that lets product teams run usability tests, prototype tests, surveys, card sorts, tree tests, and live interviews at scale, then turn the results into shareable, research-grade insight. Founded in 2018 and headquartered in London, Maze integrates with design tools like Figma and collaboration tools like Slack, Notion, and Jira, and layers research-grade AI over its testing and reporting surface. The company is venture-backed (Amplify Partners, Emergence Capital, Felicis, General Catalyst, Partech, Seedcamp) and operates a SOC 2 Type II certified, GDPR-aligned SaaS. Maze does not currently publish a public developer REST API; its extensibility is delivered through first-party product integrations and SSO. This profile captures Maze's identity, security posture, and operational surface for the API Evangelist network.
image: https://maze.co/favicon.ico
layout: provider
modified: '2026-07-20'
name: Maze
nav: Providers
network: true
overview: 'Maze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, User Research, Product Research, and Usability Testing.


  Maze''s developer surface includes pricing, signup flow, support, engineering blog, and 23 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 28.0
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maze/maze-2026-10-11T191609.png
security:
- kind: domain-security
  name: Maze Domain Security
  slug: maze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maze Vulnerability Disclosure
  slug: maze-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maze
tags:
- Company
- Artificial Intelligence
- User Research
- Product Research
- Usability Testing
- Surveys
- Prototype Testing
- Product Discovery
- Software-as-a-Service
website: https://maze.co
---
