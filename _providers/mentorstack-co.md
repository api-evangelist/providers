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
api_count: 1
apis:
- description: API for MentorStack platform, providing mentorship matching and related features.
  name: MentorStack API
  slug: mentorstack-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mentorstack-co/plans/mentorstack-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentorstack-co-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mentorstack.co/security
- group: agent
  href: https://artifacts.apis.io/mentorstack-co/llms/mentorstack-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentorstack-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/mentorstack-co/well-known/mentorstack-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentorstack-co-security.txt
- group: auth
  href: https://artifacts.apis.io/mentorstack-co/well-known/mentorstack-co-mentorstack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentorstack-co-mentorstack-security.txt
- group: agent
  href: https://artifacts.apis.io/mentorstack-co/well-known/mentorstack-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentorstack-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentorstack-co/hosts/mentorstack-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentorstack-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mentorstack.co/terms
- group: operate
  title: ''
  type: Support
  url: https://www.mentorstack.co/help
- group: start
  title: ''
  type: SignUp
  url: https://app.mentorstack.co/register
- group: auth
  title: ''
  type: Security
  url: https://www.mentorstack.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mentorstack.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mentorstack.co/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.mentorstack.co/guides/complete-guide
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mentorstack.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.mentorstack.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mentorstack.co/mentoring-software/onboarding
- group: auth
  href: https://artifacts.apis.io/mentorstack-co/security/mentorstack-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mentorstack-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mentorstack-co/security/mentorstack-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mentorstack-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mentorstack-co/security/mentorstack-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentorstack-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentorstack.co/
coverage:
  checked: '2026-11-18'
  detail: Documentation is public HTML but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL was found.
  evidence:
  - status: 200
    url: https://www.mentorstack.co/guides/complete-guide
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MentorStack offers employee mentoring software designed for lean learning and development (L&D) and talent teams. The platform automates mentor‑mentee matching on skills, goals, seniority and availability, tracks engagement, flags inactive pairs, and generates board‑ready PDF reports. It supports multiple mentoring formats, integrates with Google Calendar, Outlook, Slack and Teams, and includes AI‑driven matching and session summaries.
image: https://www.mentorstack.co/api/og?type=page&title=Your+mentoring+pilot+worked.+Now+make+it+scalable.&description=Employee+mentoring+software+that+helps+lean+L%26D+and+Talent+teams+scale+an+active+mentoring+program+with+less+manual+coordination.
layout: provider
modified: '2026-11-18'
name: MentorStack
nav: Providers
network: true
overview: 'MentorStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mentoring, AI Matching, and Program Analytics.


  MentorStack''s developer surface includes support, signup flow, pricing, documentation, changelog, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: MentorStack Plans Pricing
  plan_count: 3
  slug: mentorstack-co-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 30.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentorstack-co/mentorstack-co-2026-12-08T230746.png
security:
- kind: domain-security
  name: MentorStack Domain Security
  slug: mentorstack-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MentorStack Vulnerability Disclosure
  slug: mentorstack-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MentorStack Trust Center
  slug: mentorstack-co-trust-center
  summary_line: SOC 2, GDPR
slug: mentorstack-co
tags:
- Mentoring
- AI Matching
- Program Analytics
website: https://mentorstack.co/
---
