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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bitsound Agentic Access
  operation_count: 1
  slug: bitsound-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://bitsound.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Releases API from Bitsound — 1 operation(s) for releases.
  name: Bitsound Releases API
  slug: bitsound-com-releases-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/bitsound-com/capabilities/bitsound-com-capability-edges.yml
  title: Bitsound Business Capability Map
  type: CapabilityMap
  url: capabilities/bitsound-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitsound-com/agentic-access/bitsound-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitsound-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitsound-com/rules/bitsound-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bitsound-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bitsound-com/conformance/bitsound-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitsound-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitsound-com/llms/bitsound-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitsound-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitsound-com/well-known/bitsound-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitsound-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitsound-com/hosts/bitsound-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitsound-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitsound.com/terms
- group: operate
  title: ''
  type: Support
  url: https://bitsound.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitsound.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://bitsound.com/artists/fred-phage/releases
- group: company
  title: ''
  type: Blog
  url: https://bitsound.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://bitsound.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/bitsound-com/security/bitsound-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitsound-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitsound.com/
- group: commercial
  href: https://artifacts.apis.io/bitsound-com/terms/bitsound-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitsound-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitsound-com/privacy/bitsound-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitsound-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitsound-com/eligibility/bitsound-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitsound-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitsound-com/ai-preferences/bitsound-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitsound-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitsound-com/data-license/bitsound-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitsound-com-data-license.yml
created: '2026-11-02'
description: Bitsound is an Austrian music store founded in 1998 that sells lossless audio files (FLAC, ALAC, WAV up to 24‑bit) directly from artists. It offers a subscription‑free, DRM‑free experience, returning 90% of revenue to creators. Customers can browse artists, discover new releases, and purchase high‑quality files without copy protection.
image: https://bitsound.com/og-image.png
layout: provider
modified: '2026-11-02'
name: Bitsound
nav: Providers
network: true
overview: 'Bitsound publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Releases API. Tagged areas include Company.


  The Bitsound catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitsound''s developer surface includes support, changelog, engineering blog, API reference, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Bitsound API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: bitsound-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 38.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.16
  coverage:
    artifact_dirs: 23
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 31.8
    contract_quality: 40.7
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Bitsound Domain Security
  slug: bitsound-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitsound-com
tags:
- Company
website: https://bitsound.com/
---
