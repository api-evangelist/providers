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
    consent_identity: signal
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/synaptixbio/llms/synaptixbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synaptixbio-llms.txt
- group: agent
  href: https://artifacts.apis.io/synaptixbio/well-known/synaptixbio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synaptixbio-well-known.yml
- group: other
  href: https://artifacts.apis.io/synaptixbio/hosts/synaptixbio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synaptixbio-hosts.yml
- group: other
  href: https://artifacts.apis.io/synaptixbio/vendors/synaptixbio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synaptixbio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.synaptixbio.com/news
- group: auth
  href: https://artifacts.apis.io/synaptixbio/security/synaptixbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synaptixbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synaptixbio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.synaptixbio.com/the-science
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synaptixbio.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synaptixbio.com/terms-of-use
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.synaptixbio.com/mcp
  - status: 200
    url: https://www.synaptixbio.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: SynaptixBio is a biotech company focused on developing advanced gene‑silencing therapies for rare leukodystrophy brain disorders. Their mission is to improve the lives of patients with rare genetic white‑matter diseases by bringing to market treatments for conditions such as H‑ABC and TUBB4A‑related leukodystrophies. The company conducts research, collaborates with scientific partners, and seeks to transform lives through innovative therapies.
image: https://static.wixstatic.com/media/73af19_554da7fe290548f490637db9b4c96b0f%7Emv2.png/v1/fit/w_2500,h_1330,al_c/73af19_554da7fe290548f490637db9b4c96b0f%7Emv2.png
layout: provider
modified: '2026-12-18'
name: Synaptixbio
nav: Providers
network: true
overview: 'Synaptixbio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Gene Therapy, Rare Disease, Leukodystrophy, and Healthcare.


  Synaptixbio''s developer surface includes documentation and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 8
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
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synaptixbio Domain Security
  slug: synaptixbio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synaptixbio
tags:
- Biotechnology
- Gene Therapy
- Rare Disease
- Leukodystrophy
- Healthcare
website: https://www.synaptixbio.com
---
