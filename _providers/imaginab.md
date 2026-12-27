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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/imaginab/hosts/imaginab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imaginab-hosts.yml
- group: other
  href: https://artifacts.apis.io/imaginab/vendors/imaginab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imaginab-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imaginab.com/about/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://imaginab.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imaginab.com/about/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://imaginab.com/news-events/news/collaboration-with-merck-imaging-agent
- group: auth
  href: https://artifacts.apis.io/imaginab/security/imaginab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imaginab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imaginab.com/
coverage:
  checked: '2026-12-04'
  detail: MCP endpoint https://imaginab.com/mcp returns 403, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://imaginab.com/mcp
  reason: auth-required
  state: gated
created: '2026-12-03'
description: ImaginAb is a biotech company focused on CD8 immuno‑PET imaging to improve cancer diagnosis and treatment monitoring. The site emphasizes innovation in immuno‑oncology, offering clinical trial information, a knowledge hub, and a product portfolio centered on CD8‑targeted PET agents. Contact details, team information, and regulatory policies are publicly available, reflecting a transparent approach to advancing precision medicine.
image: https://s3.us-west-1.amazonaws.com/imaginab-website-assets/_1200x630_crop_center-center_82_none_ns/og.jpg?mtime=1623419157
layout: provider
modified: '2026-12-03'
name: ImaginAb
nav: Providers
network: true
overview: 'ImaginAb is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Imaging, Oncology, CD8, and Pets.


  ImaginAb''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ImaginAb Domain Security
  slug: imaginab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imaginab
tags:
- Biotechnology
- Imaging
- Oncology
- CD8
- Pets
website: https://imaginab.com/
---
