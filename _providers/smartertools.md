---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 3
apis:
- description: JSON-based REST web services API built into every SmarterMail installation (it replaces the legacy SOAP API, which is slated for deprecation), exposing virtually every aspect of the mail server for au
  name: SmarterMail API
  slug: smartermail-api
- description: Web services built into SmarterTrack help desk installations that let developers and system administrators add tickets on the fly, add notes, create users and more; the call reference opens from Setti
  name: SmarterTrack Web Services
  slug: smartertrack-web-services
- description: Web services built into SmarterStats installations for automating functions normally available through the product interface; the reference opens from Settings > Web Services inside each installation.
  name: SmarterStats Web Services
  slug: smarterstats-web-services
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/smartertools/integrations/smartertools-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smartertools-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/smartertools/plans/smartertools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartertools-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartertools/changelog/smartertools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartertools-changelog.yml
- group: design
  href: https://artifacts.apis.io/smartertools/lifecycle/smartertools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartertools-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartertools/conformance/smartertools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartertools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartertools/llms/smartertools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartertools-llms.txt
- group: other
  href: https://artifacts.apis.io/smartertools/hosts/smartertools-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartertools-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartertools/packages/smartertools-packages.yml
  title: ''
  type: SDKs
  url: packages/smartertools-packages.yml
- group: build
  href: https://artifacts.apis.io/smartertools/packages/smartertools-packages.yml
  title: ''
  type: Packages
  url: packages/smartertools-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.smartertools.com/smartertrack/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.smartertools.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmarterTools
- group: auth
  href: https://artifacts.apis.io/smartertools/security/smartertools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartertools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartertools.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.smartertools.com/
- group: company
  title: ''
  type: Blog
  url: https://www.smartertools.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.smartertools.com/smartermail/release-notes/current
- group: operate
  title: ''
  type: Support
  url: https://portal.smartertools.com/kb/root.aspx
- group: operate
  title: ''
  type: Community
  url: https://portal.smartertools.com/community/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartertools.com/purchase/new/smartermail
- group: start
  title: ''
  type: SignUp
  url: https://www.smartertools.com/smartertrack/signup
- group: start
  title: ''
  type: Login
  url: https://www.smartertools.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartertools.com/company/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartertools.com/company/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.smartertools.com/company/about-smartertools
- group: operate
  title: ''
  type: Contact
  url: https://www.smartertools.com/company/contact-smartertools
- group: company
  title: ''
  type: Careers
  url: https://www.smartertools.com/company/careers
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SmarterTools
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartertools/
coverage:
  checked: '2026-12-24'
  detail: SmarterTools' API references live only inside each self-hosted SmarterMail/SmarterTrack/SmarterStats install; the SmarterMail reference linked from smartertools.com (mail.smartertools.com/Documentation/api) is a shell whose data endpoint returns 401 "Missing auth" without a signed-in webmail session token, and no OpenAPI, WSDL or other contract is published.
  evidence:
  - status: 200
    url: https://mail.smartertools.com/Documentation/api
  - status: 401
    url: https://mail.smartertools.com/Documentation/data
  - status: 200
    url: https://help.smartertools.com/SmarterMail/Current/Topics/SystemAdmin/Settings/API
  reason: customer-only-docs
  state: gated
created: '2026-12-21'
description: 'SmarterTools Inc. is a Phoenix, Arizona software company founded in 2003 that builds self-hosted business software for hosting companies, ISPs and enterprises: SmarterMail, an Exchange-class email and collaboration server for Windows, Linux and Docker with native Outlook/MAPI support; SmarterTrack, help desk software with ticketing, live chat and a knowledge base, installed or hosted; and SmarterStats, web analytics built from server logs.'
image: https://www.smartertools.com/img/views/auxiliary/smartertools_socmedprv.png
layout: provider
modified: '2026-12-24'
name: SmarterTools
nav: Providers
network: true
overview: 'SmarterTools is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Server, Help Desk, and Collaboration.


  SmarterTools'' developer surface includes changelog, documentation, engineering blog, support, pricing, signup flow, and 23 more developer resources.'
plans:
- name: SmarterTools Plans Pricing
  plan_count: 1
  slug: smartertools-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: SmarterTools Rate Limits
  slug: smartertools-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmarterTools Domain Security
  slug: smartertools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartertools
tags:
- Company
- Email
- Email Server
- Help Desk
- Collaboration
- Web Analytics
- Self-Hosted
- Hosting
website: https://www.smartertools.com
---
