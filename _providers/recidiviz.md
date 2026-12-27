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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.recidiviz.org/
- group: design
  href: https://artifacts.apis.io/recidiviz/lifecycle/recidiviz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recidiviz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recidiviz/conformance/recidiviz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recidiviz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recidiviz/llms/recidiviz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recidiviz-llms.txt
- group: agent
  href: https://artifacts.apis.io/recidiviz/well-known/recidiviz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recidiviz-well-known.yml
- group: other
  href: https://artifacts.apis.io/recidiviz/hosts/recidiviz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recidiviz-hosts.yml
- group: other
  href: https://artifacts.apis.io/recidiviz/vendors/recidiviz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recidiviz-vendors.yml
- group: build
  href: https://artifacts.apis.io/recidiviz/packages/recidiviz-packages.yml
  title: ''
  type: SDKs
  url: packages/recidiviz-packages.yml
- group: build
  href: https://artifacts.apis.io/recidiviz/packages/recidiviz-packages.yml
  title: ''
  type: Packages
  url: packages/recidiviz-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.recidiviz.org/
- group: auth
  title: ''
  type: Security
  url: https://www.recidiviz.org/security
- group: auth
  href: https://artifacts.apis.io/recidiviz/security/recidiviz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recidiviz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recidiviz/security/recidiviz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recidiviz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recidiviz/security/recidiviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recidiviz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recidiviz.org/
- group: company
  title: ''
  type: Blog
  url: https://www.recidiviz.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Recidiviz/
- group: start
  title: ''
  type: Login
  url: https://www.dashboard.recidiviz.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recidiviz.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recidiviz.org/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.recidiviz.org/press
- group: other
  title: ''
  type: Leadership
  url: https://www.recidiviz.org/team
- group: company
  title: ''
  type: About
  url: https://www.recidiviz.org/about
- group: operate
  title: ''
  type: Contact
  url: https://www.recidiviz.org/contact
- group: other
  title: ''
  type: AITransparency
  url: https://www.recidiviz.org/ai
- group: other
  title: ''
  type: DataResidency
  url: https://www.recidiviz.org/ai
coverage:
  checked: '2026-12-23'
  detail: Recidiviz is a foundation-funded non-profit whose site and llms.txt describe a partner-only corrections platform (dashboard.recidiviz.org login) and open-source code on GitHub, with no developer docs, API reference or published contract anywhere on recidiviz.org.
  evidence:
  - status: 200
    url: https://www.recidiviz.org/llms.txt
  - status: 200
    url: https://www.recidiviz.org/platform
  - status: 200
    url: https://github.com/Recidiviz/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Recidiviz is a non‑profit that provides a criminal‑justice data platform for correctional agencies. The platform stitches together fragmented data to give decision‑makers tools for pre‑sentence intake, classification, sentence management, reentry planning, and supervision, aiming to save staff time, reduce costs, and improve outcomes.
image: https://cdn.prod.website-files.com/5d30f830779cc8372354a337/623e52812eb2f3129f297ba4_og.recidiviz-2.png
layout: provider
modified: '2026-12-23'
name: Recidiviz
nav: Providers
network: true
overview: 'Recidiviz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Criminal Justice, Data Platform, Corrections, Reentry, and Artificial Intelligence.


  Recidiviz''s developer surface includes engineering blog and 25 more developer resources.'
plans:
- name: Recidiviz Plans Pricing
  plan_count: 0
  slug: recidiviz-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recidiviz Domain Security
  slug: recidiviz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Recidiviz Vulnerability Disclosure
  slug: recidiviz-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Recidiviz Trust Center
  slug: recidiviz-trust-center
  summary_line: SOC 2 Type 2, CJIS, NIST 800-53, HIPAA, FedRAMP Moderate
slug: recidiviz
tags:
- Criminal Justice
- Data Platform
- Corrections
- Reentry
- Artificial Intelligence
- Non-Profit
website: https://www.recidiviz.org/
---
