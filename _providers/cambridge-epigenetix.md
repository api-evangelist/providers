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
- group: auth
  href: https://artifacts.apis.io/cambridge-epigenetix/security/cambridge-epigenetix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambridge-epigenetix-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://biomodal.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://biomodal.com/feed/
- group: company
  title: ''
  type: Website
  url: https://biomodal.com
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cambridge-epigenetix_stock/
coverage:
  checked: '2026-08-09'
  detail: Cambridge Epigenetix rebranded to biomodal in 2023 and cambridge-epigenetix.com now 301-redirects to biomodal.com, so no surface remains under this name — the company's live developer surface is profiled in the network as all/biomodal.
  evidence:
  - status: 301
    url: https://cambridge-epigenetix.com/
  - status: 200
    url: https://biomodal.com/
  - status: 403
    url: https://forgeglobal.com/cambridge-epigenetix_stock/
  reason: defunct
  state: none
created: '2026-08-09'
description: 'Cambridge Epigenetix is the Cambridge, UK genomics and epigenetics company founded on the six-base genome — resolving the four canonical DNA bases plus 5-methylcytosine and 5-hydroxymethylcytosine from a single low-input sample in one experiment — and it rebranded to biomodal in 2023. DUPLICATE RECORD: this stub was created from the secondary-market harvest backlog (Forge Global listing) under the company''s former name and profiles the same company already held in the API Evangelist network as all/biomodal, which carries the live profile (CLI command surface, domain security, blog archive, screenshots and Kin Score history). The legacy domain cambridge-epigenetix.com now 301-redirects to biomodal.com, so there is no independent Cambridge Epigenetix surface to profile. No API surface has been registered here and no artifacts have been generated, so this record does not split the company across two Kin Scores. It is queued for the duplicate-retirement procedure (survivor: biomodal).'
layout: provider
modified: '2026-10-06'
name: Cambridge Epigenetix
nav: Providers
network: true
overview: 'Cambridge Epigenetix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, Epigenetics, and Multiomics.


  Cambridge Epigenetix''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cambridge-epigenetix/cambridge-epigenetix-2026-09-02T145009.png
security:
- kind: domain-security
  name: Cambridge Epigenetix Domain Security
  slug: cambridge-epigenetix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cambridge-epigenetix
tags:
- Company
- Life Sciences
- Genomics
- Epigenetics
- Multiomics
- DNA Sequencing
- Duplicate
website: https://biomodal.com
---
