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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: Support
  url: https://sitenoar.dev/support/
- group: agent
  href: https://artifacts.apis.io/sitenoar-dev/llms/sitenoar-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitenoar-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitenoar-dev/well-known/sitenoar-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitenoar-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitenoar-dev/hosts/sitenoar-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitenoar-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitenoar-dev/vendors/sitenoar-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitenoar-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitenoar.dev/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitenoar.dev/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://sitenoar.dev/blog/
- group: auth
  href: https://artifacts.apis.io/sitenoar-dev/security/sitenoar-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitenoar-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitenoar.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sitenoar.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://sitenoar.dev/docs/inicio-rapido/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sitenoar.dev/docs/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://sitenoar.dev/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Site no Ar is a Brazilian SaaS platform that allows users to publish and host AI‑generated websites on their own custom domains. It targets small businesses, agencies and freelancers, offering plans starting at R$10 per month. The service provides an intuitive interface for creating sites, handling hosting, and managing content, positioning itself as an affordable solution for rapid web presence creation.
image: https://sitenoar.dev/og/home.png
layout: provider
modified: '2026-11-25'
name: Site no Ar
nav: Providers
network: true
overview: 'Site no Ar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Artificial Intelligence, Web Hosting, Small Business, and Brazil.


  Site no Ar''s developer surface includes support, engineering blog, documentation, getting-started guide, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 16.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.1
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Site no Ar Domain Security
  slug: sitenoar-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sitenoar-dev
tags:
- Software-as-a-Service
- Artificial Intelligence
- Web Hosting
- Small Business
- Brazil
website: https://sitenoar.dev/
---
