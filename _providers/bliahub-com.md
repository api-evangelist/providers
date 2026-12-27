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
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bliahub-com/security/bliahub-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bliahub-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bliahub-com/llms/bliahub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bliahub-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/bliahub-com/well-known/bliahub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bliahub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bliahub-com/well-known/bliahub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bliahub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bliahub-com/hosts/bliahub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bliahub-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bliahub.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bliahub.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/bliahub-com/security/bliahub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bliahub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bliahub-com/security/bliahub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bliahub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bliahub.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bliahub.com/mcp-guide.html
coverage:
  checked: '2026-12-09'
  detail: BLIA provides curated bank product term data and does not expose a software API.
  evidence:
  - status: 406
    url: https://mcp.bliahub.com/mcp/.well-known/mcp/server-card.json
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: BLIA provides a curated, sourced, and dated catalogue of Canadian bank account terms, fee structures, waivers, and welcome offers. The platform aggregates official bank disclosures, timestamps them, and offers searchable access for consumers and AI agents. By continuously monitoring bank publications, BLIA ensures that users receive up-to-date, verifiable information directly from the source, helping them understand banking costs and benefits without relying on marketing summaries.
image: https://www.bliahub.com/blia-icon-512.png
layout: provider
modified: '2026-12-09'
name: BLIA - Bank Product Terms
nav: Providers
network: true
overview: 'BLIA - Bank Product Terms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Data, Canada, and Open Data.


  BLIA - Bank Product Terms'' developer surface includes documentation and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BLIA - Bank Product Terms Domain Security
  slug: bliahub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BLIA - Bank Product Terms Vulnerability Disclosure
  slug: bliahub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bliahub-com
tags:
- Company
- Banking
- Financial Data
- Canada
- Open Data
website: https://www.bliahub.com
---
