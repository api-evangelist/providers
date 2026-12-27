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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://capgemini.vulnerability-disclosure.com/p/Policy
- group: agent
  href: https://artifacts.apis.io/capgemini/llms/capgemini-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capgemini-llms.txt
- group: auth
  href: https://artifacts.apis.io/capgemini/well-known/capgemini-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capgemini-security.txt
- group: agent
  href: https://artifacts.apis.io/capgemini/well-known/capgemini-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capgemini-well-known.yml
- group: other
  href: https://artifacts.apis.io/capgemini/hosts/capgemini-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capgemini-hosts.yml
- group: auth
  href: https://artifacts.apis.io/capgemini/security/capgemini-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capgemini-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capgemini/security/capgemini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capgemini-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.capgemini.com/
- group: company
  title: ''
  type: Blog
  url: https://www.capgemini.com/insights/
- group: company
  title: ''
  type: News
  url: https://www.capgemini.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capgemini
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capgemini
- group: operate
  title: ''
  type: Support
  url: https://www.capgemini.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capgemini.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capgemini.com/privacy-notice/
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.capgemini.com/accessibility/
- group: company
  title: ''
  type: Investors
  url: https://investors.capgemini.com/en/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/capgemini/template-github-copilot
coverage:
  checked: '2026-11-24'
  detail: Capgemini is an IT services and consulting firm whose www.capgemini.com publishes no developer portal, API reference or contract (no /openapi.json, no agent card), and api.capgemini.com answers only a 403 at its root.
  evidence:
  - status: 404
    url: https://www.capgemini.com/openapi.json
  - status: 403
    url: https://api.capgemini.com/
  - status: 404
    url: https://www.capgemini.com/.well-known/agent-card.json
  - status: 200
    url: https://www.capgemini.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Capgemini SE is a Paris-headquartered global business and technology transformation partner providing strategy, consulting, engineering, cloud, data, AI and managed services to enterprises and public-sector organizations. It does not publish a public developer program or API product of its own; its site publishes an llms.txt, a security.txt pointing to a YesWeHack vulnerability disclosure program, and a WCAG 2.2 AA accessibility statement.
image: https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg
layout: provider
modified: '2026-11-24'
name: Capgemini
nav: Providers
network: true
overview: 'Capgemini is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, IT Services, Digital Transformation, and Cloud.


  Capgemini''s developer surface includes engineering blog, product news, support, and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 14.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capgemini/capgemini-2026-12-08T195333.png
security:
- kind: domain-security
  name: Capgemini Domain Security
  slug: capgemini-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Capgemini Vulnerability Disclosure
  slug: capgemini-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: capgemini
tags:
- Company
- Consulting
- IT Services
- Digital Transformation
- Cloud
- Artificial Intelligence
- Engineering
website: https://www.capgemini.com/
---
