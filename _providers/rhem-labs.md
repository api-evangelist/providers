---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rhem-labs/plans/rhem-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rhem-labs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rhem-labs/llms/rhem-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhem-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/rhem-labs/hosts/rhem-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rhem-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/rhem-labs/vendors/rhem-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rhem-labs-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.rhem.ai/guides
- group: auth
  href: https://artifacts.apis.io/rhem-labs/security/rhem-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhem-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rhem.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rhem.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rhem.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.rhem.ai/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rhem.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: rhem.ai is a consumer storefront for the Rhosie and Rhemy care robots whose llms.txt, llms-full.txt and sitemap index only product, ordering, policy and buyer-guide pages; api.rhem.ai answers 404 and the care-homes page mentions integrations only behind a demo request.
  evidence:
  - status: 200
    url: https://www.rhem.ai/llms.txt
  - status: 404
    url: https://api.rhem.ai/
  - status: 404
    url: https://www.rhem.ai/developers
  - status: 200
    url: https://www.rhem.ai/care-homes
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Rhem Labs Inc. builds home care robots: Rhosie, an autonomous care robot in a beta program, and Rhemy, a tabletop everyday wellness companion with a touch display, wellness check-ins (blood pressure, heart rate, SpO2, temperature), radar fall detection, medication and routine reminders, SOS alerts and a family companion app, plus Halo camera-free fall detection. It also offers Rhemy for care homes. Rhem Labs is Y Combinator backed and publishes no public developer API.'
image: https://www.rhem.ai/brand/rhem-labs/icon-192.png
layout: provider
modified: '2026-12-23'
name: Rhem Labs
nav: Providers
network: true
overview: 'Rhem Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Elder Care, Health, and Wellness.


  Rhem Labs'' developer surface includes documentation, support, and 9 more developer resources.'
plans:
- name: Rhem Labs Plans Pricing
  plan_count: 5
  slug: rhem-labs-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Rhem Labs Rate Limits
  slug: rhem-labs-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rhem Labs Domain Security
  slug: rhem-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rhem-labs
tags:
- Company
- Robotics
- Elder Care
- Health
- Wellness
- Consumer Hardware
- Artificial Intelligence
website: https://rhem.ai
---
