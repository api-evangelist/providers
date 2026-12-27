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
- group: agent
  href: https://artifacts.apis.io/brixastudio-com/llms/brixastudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brixastudio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/brixastudio-com/well-known/brixastudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brixastudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/brixastudio-com/hosts/brixastudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brixastudio-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://brixastudio.com/media/ejemplos/marca.jpg
- group: auth
  href: https://artifacts.apis.io/brixastudio-com/security/brixastudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brixastudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brixastudio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brixastudio.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brixastudio.com/terms
- group: commercial
  href: https://artifacts.apis.io/brixastudio-com/terms/brixastudio-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brixastudio-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brixastudio-com/privacy/brixastudio-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brixastudio-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brixastudio-com/eligibility/brixastudio-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brixastudio-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brixastudio-com/data-license/brixastudio-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brixastudio-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Provider's website offers no machine‑readable API specification and documentation pages are absent.
  evidence:
  - status: 200
    url: https://brixastudio.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Brixa Studio provides an AI‑powered design automation platform that transforms designs from tools like Claude, Figma, and Canva into layered templates. Users can generate on‑brand graphics, social posts, data slides, and LinkedIn carousels at scale, with a web‑based application that supports multiple languages and integrates with AI assistants for endless publishing.
image: https://brixastudio.com/media/poster-16x9.jpg
layout: provider
modified: '2026-11-03'
name: Brixa Studio
nav: Providers
network: true
overview: Brixa Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Artificial Intelligence, Automation, Templates, and Web App.
random_paper: 2
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Brixa Studio Domain Security
  slug: brixastudio-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brixastudio-com
tags:
- Design
- Artificial Intelligence
- Automation
- Templates
- Web App
website: https://brixastudio.com/
---
