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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/interactions/well-known/interactions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interactions-well-known.yml
- group: other
  href: https://artifacts.apis.io/interactions/vendors/interactions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interactions-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/interactions/llms/interactions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interactions-llms.txt
- group: other
  href: https://artifacts.apis.io/interactions/hosts/interactions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interactions-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.soundhound.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.soundhound.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.soundhound.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.soundhound.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.soundhound.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.soundhound.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.soundhound.com/getting-started/installation
- group: docs
  title: ''
  type: Documentation
  url: https://help.soundhound.com/
- group: company
  title: ''
  type: Website
  url: https://www.soundhound.com/resource/interactions-now-part-of-soundhound-ai
- group: auth
  href: https://artifacts.apis.io/interactions/security/interactions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/interactions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/interactions/security/interactions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interactions-domain-security.yml
coverage:
  checked: '2026-12-04'
  detail: The Interactions documentation page provides product information but no public machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.soundhound.com/resource/interactions-now-part-of-soundhound-ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Interactions is a conversational AI platform now part of SoundHound AI. It provides tools for building voice and chat agents, integrating AI-driven interactions across customer service, digital assistants, and enterprise workflows. The platform offers APIs for managing agents, handling conversations, and accessing analytics, enabling businesses to deploy conversational experiences at scale across multiple channels.
image: https://cdn.prod.website-files.com/6a345261bd44760540d30e34/6a834d0280f489e8f8b94df8_Deep%20purple.avif
layout: provider
modified: '2026-12-04'
name: Interactions
nav: Providers
network: true
overview: 'Interactions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Voice, Chatbots, and Enterprise.


  Interactions'' developer surface includes support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 17.9
      score: 32.0
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interactions/interactions-2026-12-08T220930.png
security:
- kind: domain-security
  name: Interactions Domain Security
  slug: interactions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Interactions Vulnerability Disclosure
  slug: interactions-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: interactions
tags:
- Company
- Conversational AI
- Voice
- Chatbots
- Enterprise
website: https://www.soundhound.com/resource/interactions-now-part-of-soundhound-ai
---
