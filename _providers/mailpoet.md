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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://bridge.mailpoet.com
  baseurl_source: declared
  description: 'Mailpoet API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Mailpoet API
  slug: mailpoet-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/mailpoet/rules/mailpoet-rules.yml
  title: ''
  type: Spectral
  url: rules/mailpoet-rules.yml
- group: design
  href: https://artifacts.apis.io/mailpoet/vocabulary/mailpoet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailpoet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailpoet/conformance/mailpoet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailpoet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailpoet/llms/mailpoet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailpoet-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailpoet/well-known/mailpoet-account-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailpoet-account-security.txt
- group: agent
  href: https://artifacts.apis.io/mailpoet/well-known/mailpoet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailpoet-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailpoet/hosts/mailpoet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailpoet-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailpoet.com/
- group: auth
  href: https://artifacts.apis.io/mailpoet/security/mailpoet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailpoet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailpoet.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mailpoet.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.mailpoet.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://account.mailpoet.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://automattic.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://automattic.com/privacy/
created: '2026-11-16'
description: MailPoet is an email marketing and newsletter plugin for WordPress, enabling site owners to create, send, and automate email campaigns directly from their WordPress dashboard. Founded in 2011, the open‑source solution offers features such as drag‑and‑drop email design, subscriber management, WooCommerce integration, automated welcome and abandoned‑cart emails, and detailed analytics. Over 500,000 websites use MailPoet to engage their audiences, with plans ranging from a free tier to premium subscriptions for high‑volume senders.
image: https://i0.wp.com/www.mailpoet.com/wp-content/uploads/2018/02/mailpoet.png
layout: provider
modified: '2026-11-16'
name: Mailpoet
nav: Providers
network: true
overview: 'Mailpoet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, WordPress, Newsletters, Open Source, and Software-as-a-Service.


  The Mailpoet catalog on APIs.io includes 1 Spectral governance ruleset.


  Mailpoet''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Mailpoet API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: mailpoet-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 7.0
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailpoet/mailpoet-2026-12-08T225811.png
security:
- kind: domain-security
  name: Mailpoet Domain Security
  slug: mailpoet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailpoet
tags:
- Email Marketing
- WordPress
- Newsletters
- Open Source
- Software-as-a-Service
website: https://mailpoet.com/
---
