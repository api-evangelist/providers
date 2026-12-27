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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/mederva/integrations/mederva-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mederva-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/mederva/well-known/mederva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mederva-well-known.yml
- group: other
  href: https://artifacts.apis.io/mederva/hosts/mederva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mederva-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://medervahealth.com/blog/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://medervahealth.com/blog/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medervahealth
- group: auth
  href: https://artifacts.apis.io/mederva/security/mederva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mederva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medervahealth.com/
- group: company
  title: ''
  type: About
  url: https://medervahealth.com/about
- group: company
  title: ''
  type: Partners
  url: https://partners.medervahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://medervahealth.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://medervahealth.com/book-a-call
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medervahealth.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medervahealth.com/legal/terms
- group: auth
  title: ''
  type: HIPAANotice
  url: https://medervahealth.com/legal/hipaa
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mederva
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/medervahealth
created: '2026-12-09'
description: Mederva (Mederva Health, Inc.) is a Y Combinator-backed preventive and behavioral health program offering longevity care covered by insurance. It brings a patient's medical records, lab results, wearable data and behavioral data into a single hub, analyzes them against longevity research to find the changes with the most impact, and builds a personalized protocol delivered with a dedicated one-to-one health coach. Through Mederva Health for Practices it partners with medical practices to deliver reimbursable preventive care between visits, with EHR integrations. No public developer API or documentation was found on its site.
image: https://framerusercontent.com/images/Gf1TEivcG30B1DfYd3uBNAqAW2I.png
layout: provider
modified: '2026-12-09'
name: Mederva
nav: Providers
network: true
overview: 'Mederva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Preventive Care, Behavioral Health, and Longevity.


  Mederva''s developer surface includes changelog, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Mederva Plans Pricing
  plan_count: 0
  slug: mederva-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Mederva Rate Limits
  slug: mederva-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mederva Domain Security
  slug: mederva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mederva
tags:
- Company
- Healthcare
- Preventive Care
- Behavioral Health
- Longevity
- Health Coaching
- Wearables
- Health Data
website: https://medervahealth.com/
---
