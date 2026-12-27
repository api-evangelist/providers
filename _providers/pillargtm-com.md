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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://pillargtm.com/security/
- group: agent
  href: https://artifacts.apis.io/pillargtm-com/llms/pillargtm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pillargtm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pillargtm-com/well-known/pillargtm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pillargtm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pillargtm-com/hosts/pillargtm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pillargtm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pillargtm-com/vendors/pillargtm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pillargtm-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pillargtm.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://pillargtm.com/press/
- group: auth
  href: https://artifacts.apis.io/pillargtm-com/security/pillargtm-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pillargtm-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pillargtm-com/security/pillargtm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillargtm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pillargtm.com/
- group: operate
  title: ''
  type: Support
  url: https://pillargtm.com/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://pillargtm.com/demo/
coverage:
  checked: '2026-11-21'
  detail: The provider website is a JavaScript‑rendered site with no machine‑readable API specifications discovered.
  evidence:
  - status: 200
    url: https://pillargtm.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Pillar provides an AI‑native Revenue Architecture Operating System designed for go‑to‑market teams in EdTech, the public sector, and B2B SaaS. The platform unifies account intelligence, pipeline management, territory economics, and renewal operations in a governed layer that sits above CRMs, offering vertical intelligence and AI‑driven insights to help revenue teams make data‑backed decisions.
image: https://pillargtm.com/og-pillar-v2.png?v=20260509
layout: provider
modified: '2026-11-20'
name: Pillar
nav: Providers
network: true
overview: 'Pillar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Architecture, EdTech, Public Sector, B2B SaaS, and AI-native.


  Pillar''s developer surface includes support, getting-started guide, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pillar Domain Security
  slug: pillargtm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pillar Trust Center
  slug: pillargtm-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: pillargtm-com
tags:
- Revenue Architecture
- EdTech
- Public Sector
- B2B SaaS
- AI-native
website: https://pillargtm.com/
---
