---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The API behind the yhangry developer programme that lets holiday rental sites and property managers embed private chef booking. Integrators obtain a clientId from the sign-in-only Yhangry Developers P
  name: yhangry Partner SDK API
  slug: yhangry-partner-sdk
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/yhangry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yhangry/components/yhangry-components.yml
  title: ''
  type: Components
  url: components/yhangry-components.yml
- group: agent
  href: https://artifacts.apis.io/yhangry/well-known/yhangry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yhangry-well-known.yml
- group: other
  href: https://artifacts.apis.io/yhangry/hosts/yhangry-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yhangry-hosts.yml
- group: other
  href: https://artifacts.apis.io/yhangry/vendors/yhangry-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yhangry-vendors.yml
- group: build
  href: https://artifacts.apis.io/yhangry/packages/yhangry-packages.yml
  title: ''
  type: SDKs
  url: packages/yhangry-packages.yml
- group: build
  href: https://artifacts.apis.io/yhangry/packages/yhangry-packages.yml
  title: ''
  type: Packages
  url: packages/yhangry-packages.yml
- group: company
  title: ''
  type: Website
  url: https://yhangry.com/
- group: auth
  href: https://artifacts.apis.io/yhangry/security/yhangry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yhangry-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.yhangry.com/
- group: company
  title: ''
  type: Blog
  url: https://yhangry.com/blog/
- group: start
  title: ''
  type: Login
  url: https://yhangry.com/booking/customer-login
- group: start
  title: ''
  type: SignUp
  url: https://yhangry.com/booking/customer-register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yhangry.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yhangry.com/terms-and-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yhangry
- group: operate
  title: ''
  type: Support
  url: https://yhangry.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yhangry/
- group: company
  title: ''
  type: Partners
  url: https://partners.yhangry.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://yhangry.com/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://yhangry.com/privacy-policy/
created: '2026-12-24'
description: yhangry is a UK-founded, Y Combinator-backed marketplace for booking private chefs for dinner parties, birthdays, corporate events, weddings and multi-day stays, where customers send event details and receive personalised menus and quotes from vetted chefs. It is expanding into the US through a property-manager partner programme, and offers a login-gated developer portal plus a React SDK (@yhangry/sdk) for embedding its private chef booking widget in holiday rental websites. Operated by yhangry UK Marketplaces Limited and Yhangry, Inc.
layout: provider
modified: '2026-12-24'
name: yhangry
nav: Providers
network: true
overview: 'yhangry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Private Chef, Event Catering, United Kingdom, Corporate Events, and Wedding Catering.


  yhangry''s developer surface includes engineering blog, signup flow, support, and 18 more developer resources.'
plans:
- name: yhangry Plans Pricing
  plan_count: 0
  slug: yhangry-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: yhangry Rate Limits
  slug: yhangry-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 4.8
  provenance:
    mcp: unknown
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: yhangry Domain Security
  slug: yhangry-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: business-context-intake
  slug: yhangry-business-context-intake
  url: https://artifacts.apis.io/yhangry/skills/yhangry-business-context-intake.md
- name: competitor-research
  slug: yhangry-competitor-research
  url: https://artifacts.apis.io/yhangry/skills/yhangry-competitor-research.md
- name: guest-communication-draft
  slug: yhangry-guest-communication-draft
  url: https://artifacts.apis.io/yhangry/skills/yhangry-guest-communication-draft.md
- name: reservation-system-send
  slug: yhangry-reservation-system-send
  url: https://artifacts.apis.io/yhangry/skills/yhangry-reservation-system-send.md
- name: upsell-suggestions
  slug: yhangry-upsell-suggestions
  url: https://artifacts.apis.io/yhangry/skills/yhangry-upsell-suggestions.md
- name: vacation-rental-upsell-agent
  slug: yhangry-vacation-rental-upsell-agent
  url: https://artifacts.apis.io/yhangry/skills/yhangry-vacation-rental-upsell-agent.md
- name: yhangry-chef-offering
  slug: yhangry-yhangry-chef-offering
  url: https://artifacts.apis.io/yhangry/skills/yhangry-yhangry-chef-offering.md
slug: yhangry
tags:
- Private Chef
- Event Catering
- United Kingdom
- Corporate Events
- Wedding Catering
website: https://yhangry.com/
---
