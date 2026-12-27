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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/madpublishing-ch/llms/madpublishing-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madpublishing-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/madpublishing-ch/well-known/madpublishing-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/madpublishing-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/madpublishing-ch/hosts/madpublishing-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/madpublishing-ch-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://madpublishing.ch/en/terms
- group: operate
  title: ''
  type: Support
  url: https://support.madpublishing.ch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://madpublishing.ch/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://madpublishing.ch/fr/aide/plans-et-options
- group: start
  title: ''
  type: Login
  url: https://madpublishing.ch/login
- group: company
  title: ''
  type: Blog
  url: https://madpublishing.ch/blog
- group: auth
  href: https://artifacts.apis.io/madpublishing-ch/security/madpublishing-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madpublishing-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://madpublishing.ch/
coverage:
  checked: '2026-11-17'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.madpublishing.ch/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: MADLAB Publishing offers AI‑assisted website building without a traditional CMS. Based in Switzerland, the service lets users create, edit, and host sites using large language models like Claude and ChatGPT, handling domain setup, hosting, and content management through a conversational interface. The platform targets agencies, freelancers, and businesses seeking rapid, code‑free site deployment with integrated e‑commerce and SEO tools.
image: https://madpublishing.ch/img/og.jpg
layout: provider
modified: '2026-11-17'
name: MADLAB Publishing
nav: Providers
network: true
overview: 'MADLAB Publishing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Swiss, NoCMS, and E-Commerce.


  MADLAB Publishing''s developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/madpublishing-ch/madpublishing-ch-2026-12-08T225723.png
security:
- kind: domain-security
  name: MADLAB Publishing Domain Security
  slug: madpublishing-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: madpublishing-ch
tags:
- Artificial Intelligence
- Website Builder
- Swiss
- NoCMS
- E-Commerce
website: https://madpublishing.ch/
---
