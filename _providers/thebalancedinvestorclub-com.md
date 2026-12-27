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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/plans/thebalancedinvestorclub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thebalancedinvestorclub-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://thebalancedinvestorclub.com/terms
- group: agent
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/llms/thebalancedinvestorclub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebalancedinvestorclub-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/well-known/thebalancedinvestorclub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thebalancedinvestorclub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/well-known/thebalancedinvestorclub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thebalancedinvestorclub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/hosts/thebalancedinvestorclub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thebalancedinvestorclub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/vendors/thebalancedinvestorclub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thebalancedinvestorclub-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://thebalancedinvestorclub.com/news
- group: start
  title: ''
  type: Login
  url: https://thebalancedinvestorclub.com/login
- group: auth
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/security/thebalancedinvestorclub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thebalancedinvestorclub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thebalancedinvestorclub-com/security/thebalancedinvestorclub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thebalancedinvestorclub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebalancedinvestorclub.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://thebalancedinvestorclub.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://thebalancedinvestorclub.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.thebalancedinvestorclub.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://thebalancedinvestorclub.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebalancedinvestorclub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebalancedinvestorclub.com/privacy
coverage:
  checked: '2026-11-26'
  detail: No public OpenAPI, AsyncAPI, GraphQL or other contract found despite documentation pages.
  evidence:
  - status: 200
    url: https://thebalancedinvestorclub.com/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Balanced Investor Club provides financial education and AI‑powered tools for DIY investors. It offers a trading journal, AI companion plugins, market insights, and a community platform aimed at improving investing habits through accessible data and clear guidance. The service emphasizes open education, sustainability goals, and free tools for all skill levels.
image: https://thebalancedinvestorclub.com/opengraph-image?29107ee70d000d57
layout: provider
modified: '2026-11-26'
name: The Balanced Investor Club
nav: Providers
network: true
overview: 'The Balanced Investor Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Education, Artificial Intelligence, Community, and Investing.


  The Balanced Investor Club''s developer surface includes getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: The Balanced Investor Club Plans Pricing
  plan_count: 3
  slug: thebalancedinvestorclub-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 18.4
      score: 19.3
      weight: 0.15
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 24.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Balanced Investor Club Domain Security
  slug: thebalancedinvestorclub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Balanced Investor Club Vulnerability Disclosure
  slug: thebalancedinvestorclub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thebalancedinvestorclub-com
tags:
- Finance
- Education
- Artificial Intelligence
- Community
- Investing
website: https://thebalancedinvestorclub.com/
---
