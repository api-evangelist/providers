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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TextClean provides a browser‑based text cleaning service; the API surface is not publicly documented.
  name: TextClean API
  slug: textclean-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/textclean-org/hosts/textclean-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textclean-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/textclean-org/vendors/textclean-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/textclean-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/textclean-org/security/textclean-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textclean-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textclean.org/
- group: docs
  title: ''
  type: Documentation
  url: https://textclean.org/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://textclean.org/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://textclean.org/clean-document/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textclean.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://textclean.org/terms/
- group: operate
  title: ''
  type: Support
  url: https://textclean.org/contact/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract was found despite probing API host and MCP docs.
  evidence:
  - status: 0
    url: https://api.textclean.org/openapi.json
  - status: 200
    url: https://textclean.org/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TextClean is a private text cleaning service operated by Siddha Tantra Arts AB in Sweden. It provides a browser-based workbench that deterministically cleans copied PDF text, HTML, chat transcripts, and other messy documents. The tool runs locally in the browser, never sending user text to the server, and offers features such as removing invisible characters, deduplicating lines, and preserving original content. It is funded by display advertising on editorial guides and aims to give users clear control over text transformations without compromising privacy.
layout: provider
modified: '2026-11-26'
name: TextClean
nav: Providers
network: true
overview: 'TextClean is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text Cleaning, Privacy, Browser Tool, Sweden, and Open Source.


  TextClean''s developer surface includes documentation, API reference, getting-started guide, support, and 6 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 14.3
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: TextClean Domain Security
  slug: textclean-org-domain-security
  summary_line: TLSv1.3
slug: textclean-org
tags:
- Text Cleaning
- Privacy
- Browser Tool
- Sweden
- Open Source
website: https://textclean.org/
---
