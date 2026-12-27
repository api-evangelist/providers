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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/innovorder/llms/innovorder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innovorder-llms.txt
- group: agent
  href: https://artifacts.apis.io/innovorder/well-known/innovorder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innovorder-well-known.yml
- group: other
  href: https://artifacts.apis.io/innovorder/hosts/innovorder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innovorder-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innovorder.com/mentions-legales-et-cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innovorder.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.innovorder.com/en/blog/pricing-strategy-slash-prices-to-attract-more-customers
- group: company
  title: ''
  type: Newsroom
  url: https://www.innovorder.com/en/media
- group: company
  title: ''
  type: Blog
  url: https://www.innovorder.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InnovOrder
- group: auth
  href: https://artifacts.apis.io/innovorder/security/innovorder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovorder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innovorder.com
coverage:
  checked: '2026-12-04'
  detail: No machine‑readable API specification was found on the provider’s website or API host.
  evidence:
  - status: 200
    url: https://www.innovorder.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Innovorder provides digital ordering and point‑of‑sale solutions for the restaurant industry. Founded in 2014, the French company offers self‑service kiosks, QR‑code ordering, tablet‑based pads, and integrated payment and analytics platforms to help eateries streamline operations, reduce queues, and increase sales. Their suite includes hardware, cloud software, and API access for developers to build custom integrations and extend functionality across ordering, payments, loyalty, and kitchen management.
image: https://www.innovorder.com/assets/images/cotcot.png
layout: provider
modified: '2026-12-04'
name: Innovorder
nav: Providers
network: true
overview: 'Innovorder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant Tech, Point-of-Sale, Digital Ordering, and Software-as-a-Service.


  Innovorder''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innovorder/innovorder-2026-12-08T220654.png
security:
- kind: domain-security
  name: Innovorder Domain Security
  slug: innovorder-domain-security
  summary_line: TLSv1.3 · HSTS
slug: innovorder
tags:
- Restaurant Tech
- Point-of-Sale
- Digital Ordering
- Software-as-a-Service
website: https://www.innovorder.com
---
