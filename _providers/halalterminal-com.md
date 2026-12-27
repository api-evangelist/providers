---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/halalterminal-com/plans/halalterminal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/halalterminal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/halalterminal-com/conformance/halalterminal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halalterminal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/halalterminal-com/llms/halalterminal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halalterminal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/halalterminal-com/hosts/halalterminal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halalterminal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/halalterminal-com/vendors/halalterminal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halalterminal-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.halalterminal.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.halalterminal.com/
- group: auth
  title: ''
  type: Security
  url: https://www.halalterminal.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halalterminal.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.halalterminal.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://api.halalterminal.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.halalterminal.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.halalterminal.com/blog/posts/halal-api-quickstart-python-javascript
- group: docs
  title: ''
  type: APIReference
  url: https://api.halalterminal.com/redoc
- group: auth
  href: https://artifacts.apis.io/halalterminal-com/security/halalterminal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halalterminal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halalterminal-com/security/halalterminal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halalterminal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halalterminal.com/
created: '2026-11-10'
description: Halal Terminal is a Shariah‑compliant wealth platform offering a simple, screen‑based investment experience. It provides access to over 200,000 stocks and ETFs across five major Shariah standards (AAOIFI, DJIM, FTSE, MSCI, S&P), along with portfolio management, dollar‑cost averaging, and Zakat calculation tools, enabling users to invest in line with Islamic finance principles.
image: https://www.halalterminal.com/screen.webp
layout: provider
modified: '2026-11-10'
name: Halal Terminal
nav: Providers
network: true
overview: 'Halal Terminal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Islamic Finance, Investment, Wealth Management, and Shariah Compliance.


  Halal Terminal''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, and 12 more developer resources.'
plans:
- name: Halal Terminal Plans Pricing
  plan_count: 8
  slug: halalterminal-com-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 25.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 27.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/halalterminal-com/halalterminal-com-2026-12-08T213754.png
security:
- kind: domain-security
  name: Halal Terminal Domain Security
  slug: halalterminal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Halal Terminal Vulnerability Disclosure
  slug: halalterminal-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: halalterminal-com
tags:
- Finance
- Islamic Finance
- Investment
- Wealth Management
- Shariah Compliance
- Company
website: https://halalterminal.com/
---
