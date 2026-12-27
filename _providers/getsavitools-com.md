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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tax and finance tools API documented at GetsaviTools.
  name: Savi Tools API
  slug: savi-tools-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/getsavitools-com/changelog/getsavitools-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsavitools-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getsavitools-com/security/getsavitools-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getsavitools-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getsavitools-com/conformance/getsavitools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsavitools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsavitools-com/llms/getsavitools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsavitools-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getsavitools-com/well-known/getsavitools-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsavitools-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getsavitools-com/well-known/getsavitools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsavitools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsavitools-com/hosts/getsavitools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsavitools-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsavitools.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://getsavitools.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsavitools.com/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getsavitools.com/en/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://getsavitools.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/getsavitools-com/security/getsavitools-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsavitools-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getsavitools-com/security/getsavitools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsavitools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsavitools.com/
created: '2026-11-10'
description: Savi Tools, offered by Savi Gurus LLC, provides tax and finance tools tailored for US self‑employed individuals and small businesses. The platform tracks mileage, expenses, and invoices for free, with paid plans adding invoicing, reporting, tax set‑aside calculations, and integrations with accounting software. It aims to simplify financial management so users can focus on running their business rather than bookkeeping.
layout: provider
modified: '2026-11-10'
name: Savi Gurus LLC
nav: Providers
network: true
overview: 'Savi Gurus LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Self-Employed, Software-as-a-Service, and Tools.


  Savi Gurus LLC''s developer surface includes changelog, support, documentation, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 21.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsavitools-com/getsavitools-com-2026-12-08T212159.png
security:
- kind: domain-security
  name: Savi Gurus LLC Domain Security
  slug: getsavitools-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Savi Gurus LLC Vulnerability Disclosure
  slug: getsavitools-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getsavitools-com
tags:
- Finance
- Tax
- Self-Employed
- Software-as-a-Service
- Tools
- Company
website: https://getsavitools.com/
---
