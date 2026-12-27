---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://rest.ceros.com
  baseurl_source: declared
  description: The accounts API from Ceros — 1 operation(s) for accounts.
  name: Ceros Accounts API
  phrasing_intents:
  - id: getCurrentAccount
    intent: Get the account tied to my API key
    question: Which Ceros account does my API key belong to?
  phrasing_ops: 1
  slug: ceros-accounts-api
- baseURL: https://rest.ceros.com
  baseurl_source: declared
  description: The embedCodes API from Ceros — 1 operation(s) for embedcodes.
  name: Ceros Embed Codes API
  phrasing_intents:
  - id: getEmbedCodes
    intent: Get embed codes for an experience
    question: How do I get the embed code for a Ceros experience?
  phrasing_ops: 1
  slug: ceros-embedcodes-api
- baseURL: https://rest.ceros.com
  baseurl_source: declared
  description: The experience API from Ceros — 1 operation(s) for experience.
  name: Ceros Experience API
  phrasing_intents:
  - id: listFolderExperiences
    intent: List experiences in a folder
    question: Which experiences are in a given folder?
  phrasing_ops: 1
  slug: ceros-experience-api
- baseURL: https://rest.ceros.com
  baseurl_source: declared
  description: The experiencePage API from Ceros — 6 operation(s) for experiencepage.
  name: Ceros Experience Page API
  phrasing_intents:
  - id: getAllExperiencePages
    intent: List pages in an experience
    question: What pages make up a Ceros experience?
  - id: createPage
    intent: Add a page to an experience
    question: How do I add a new blank page to an experience?
  - id: deletePage
    intent: Delete a page from an experience
    question: How do I remove a page from an experience?
  - id: applyPageTemplate
    intent: Apply a template to a page
    question: How do I apply a template to an existing page?
  - id: batchUpdatePage
    intent: Update several page properties at once
    question: Can I change multiple page properties in one request?
  - id: getCmlForSelector
    intent: Get a page's CML for a selector
    question: How do I get the CML of a page element by its CSS selector?
  - id: duplicatePage
    intent: Duplicate a page in an experience
    question: How do I copy a page into an experience?
  phrasing_ops: 7
  slug: ceros-experiencepage-api
- baseURL: https://rest.ceros.com
  baseurl_source: declared
  description: The folders API from Ceros — 1 operation(s) for folders.
  name: Ceros Folders API
  phrasing_intents:
  - id: getFolderTree
    intent: Get the folder tree for an account
    question: How do I get the folder tree for an account?
  phrasing_ops: 1
  slug: ceros-folders-api
- baseURL: https://view.ceros.com
  baseurl_source: contract
  description: The o Embed API from Ceros — 1 operation(s) for o embed.
  name: Ceros o Embed API
  phrasing_intents:
  - id: getOEmbed
    intent: Resolve a Ceros experience URL to an embed
    question: How do I get the embed code for a published Ceros experience?
  phrasing_ops: 1
  slug: ceros-o-embed-api
artifact_total: 22
collections:
- collection_type: open
  name: Ceros Accounts API
  slug: open-ceros-accounts-api
- collection_type: open
  name: Ceros Embed Codes API
  slug: open-ceros-embedcodes-api
- collection_type: open
  name: Ceros Experience API
  slug: open-ceros-experience-api
- collection_type: open
  name: Ceros Public Experience Page API
  slug: open-ceros-experiencepage-api
- collection_type: open
  name: Ceros Folders API
  slug: open-ceros-folders-api
- collection_type: open
  name: Ceros Oembed API
  slug: open-ceros-oembed-api
common:
- group: commercial
  href: https://artifacts.apis.io/ceros/plans/ceros-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ceros-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ceros/capabilities/ceros-capability-edges.yml
  title: Ceros Business Capability Map
  type: CapabilityMap
  url: capabilities/ceros-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ceros/mcp/ceros-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ceros-mcp.yml
- group: other
  href: https://artifacts.apis.io/ceros/overlays/ceros-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ceros-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ceros.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ceros.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ceros.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ceros.com/api/public/ceros-public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ceros.com/guides/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://educate.ceros.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.ceros.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.ceros.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ceros
- group: operate
  title: ''
  type: Roadmap
  url: https://portal.productboard.com/ceros/7-ceros-staging-roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ceros.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.ceros.com/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.ceros.com/demo-request/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ceros.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ceros.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ceros.com/
- group: auth
  href: https://artifacts.apis.io/ceros/security/ceros-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ceros-trust-center.yml
- group: build
  href: https://artifacts.apis.io/ceros/packages/ceros-packages.yml
  title: ''
  type: Packages
  url: packages/ceros-packages.yml
- group: build
  href: https://artifacts.apis.io/ceros/packages/ceros-packages.yml
  title: ''
  type: SDKs
  url: packages/ceros-packages.yml
- group: design
  href: https://artifacts.apis.io/ceros/components/ceros-components.yml
  title: ''
  type: Components
  url: components/ceros-components.yml
- group: agent
  href: https://artifacts.apis.io/ceros/llms/ceros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceros-llms.txt
- group: agent
  href: https://artifacts.apis.io/ceros/well-known/ceros-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ceros-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ceros/authentication/ceros-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ceros-authentication.yml
- group: design
  href: https://artifacts.apis.io/ceros/conventions/ceros-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ceros-conventions.yml
- group: design
  href: https://artifacts.apis.io/ceros/lifecycle/ceros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ceros-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ceros/changelog/ceros-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ceros-changelog.yml
- group: design
  href: https://artifacts.apis.io/ceros/errors/ceros-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ceros-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ceros/data-model/ceros-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ceros-data-model.yml
- group: design
  href: https://artifacts.apis.io/ceros/conformance/ceros-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ceros-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ceros/security/ceros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceros-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ceros/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ceros/terms/ceros-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ceros-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ceros/privacy/ceros-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ceros-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ceros/compliance/ceros-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ceros-compliance.yml
- group: other
  href: https://artifacts.apis.io/ceros/eligibility/ceros-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ceros-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ceros/ai-preferences/ceros-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ceros-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ceros/data-license/ceros-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ceros-data-license.yml
created: '2026-08-09'
description: Ceros is an experiential content platform used by marketing, design and agency teams to build interactive, no-code web content — microsites, landing pages, interactive reports, infographics, pitch decks and embeddable experiences — in a browser design studio and publish them to a CDN. Its developer surface is three separate things. A small read-only REST Public API at rest.ceros.com walks accounts, folders, experiences and embed codes behind a bearer API key, versioned by dated snapshots selected with the x-ceros-api-version header. A browser-side Flex Experience SDK, delivered as an ES module from the Ceros CDN, scripts a published experience at runtime — setting text, controlling media and states, toggling visibility and navigating pages. And a public oEmbed 1.0 endpoint on view.ceros.com, together with first-party connectors for Adobe Experience Manager, Contentful, Optimizely and WordPress, places an experience inside another platform. Ceros also operates MarkUp, its visual
  commenting and collaboration product.
examples:
- key_count: 10
  name: Ceros Oembed Response
  slug: ceros-oembed-response
finops:
- has_sources: true
  method: derived
  name: Ceros Finops
  primary_unit: ''
  service_category: ''
  slug: ceros-finops
  template: true
image: https://www.ceros.com/favicon.ico
layout: provider
modified: '2026-08-09'
name: Ceros
nav: Providers
network: true
overview: 'Ceros publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Embed Codes API, Experience API, and 3 more. Tagged areas include Content Management, Interactive Content, Digital Experience, Embed, and oEmbed.


  The Ceros catalog on APIs.io includes 1 Spectral governance ruleset.


  Ceros'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Ceros Plans Pricing
  plan_count: 3
  slug: ceros-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ceros API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: ceros-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ceros/ceros-2026-08-17T080810.png
security:
- kind: authentication
  name: Ceros Authentication
  slug: ceros-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ceros Domain Security
  slug: ceros-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ceros Trust Center
  slug: ceros-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: ceros-find-and-embed-an-experience
  slug: ceros-find-and-embed-an-experience
  url: https://artifacts.apis.io/ceros/skills/ceros-find-and-embed-an-experience.md
- name: ceros-pin-and-upgrade-an-api-version
  slug: ceros-pin-and-upgrade-an-api-version
  url: https://artifacts.apis.io/ceros/skills/ceros-pin-and-upgrade-an-api-version.md
- name: ceros-script-a-published-flex-experience
  slug: ceros-script-a-published-flex-experience
  url: https://artifacts.apis.io/ceros/skills/ceros-script-a-published-flex-experience.md
slug: ceros
tags:
- Content Management
- Interactive Content
- Digital Experience
- Embed
- oEmbed
- CMS Integration
- Marketing
- Design
- No-Code
- Content Delivery
- Media and Publishing
- SDK
website: https://www.ceros.com/
---
