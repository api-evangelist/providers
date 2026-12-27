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
api_count: 1
apis:
- description: Etro provides API reference documentation for Mako's tools and components.
  name: Etro API
  slug: etro-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mako-code-dev/llms/mako-code-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mako-code-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mako-code-dev/hosts/mako-code-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mako-code-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mako-code-dev/vendors/mako-code-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mako-code-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etro.mako-code.dev/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://etro.mako-code.dev/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://etro.mako-code.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://etro.mako-code.dev/docs/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://etro.mako-code.dev/components/setup-checklist
- group: auth
  href: https://artifacts.apis.io/mako-code-dev/security/mako-code-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mako-code-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mako-code.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mako-code
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@mako-code.dev
coverage:
  checked: '2026-12-25'
  detail: 'Marked dead 2026-12-25: mako-code.dev is an individual developer''s personal portfolio, not a company or API provider.'
  evidence:
  - status: '200'
    url: https://mako-code.dev/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Mako is a personal portfolio and project showcase site created by the developer behind the mako-code.dev domain. It presents a collection of self‑hosted tools, experimental home‑server integrations, and creative web projects. The site emphasizes privacy‑first design, minimal third‑party tracking, and open‑source code links, offering visitors insight into bespoke software solutions and a gateway to the developer’s GitHub and contact channels.
image: https://mako-code.dev/assets/sumi/share/home.png
layout: provider
modified: '2026-12-24'
name: Mako
nav: Providers
network: true
overview: 'Mako is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Portfolio, Personal, Open Source, Privacy, and Developers.


  Mako''s developer surface includes documentation, changelog, getting-started guide, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 19.0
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mako Domain Security
  slug: mako-code-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mako-code-dev
tags:
- Portfolio
- Personal
- Open Source
- Privacy
- Developers
website: https://mako-code.dev/
---
