---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 2
  name: Short.io Agentic Access
  operation_count: 106
  slug: short-io-agentic-access
  summary_line: 106 operations · 73 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Audit API from Short.io — 1 operation(s) for audit.
  name: Short.io Audit API
  phrasing_intents:
  - id: listAudit
    intent: List audit log entries
    question: Who changed or deleted a link in my team recently?
  phrasing_ops: 1
  slug: short-io-audit-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Domain DNS API from Short.io — 1 operation(s) for domain dns.
  name: Short.io Domain DNS API
  phrasing_intents:
  - id: listDnsrecord
    intent: List DNS records for a domain
    question: What DNS records are set up for my Short.io domain?
  - id: createDnsrecord
    intent: Create DNS records for a domain
    question: How do I add a TXT record so my domain can receive email?
  - id: deleteDnsrecord
    intent: Delete DNS records from a domain
    question: How do I remove a single DNS record from my domain?
  phrasing_ops: 3
  slug: short-io-domain-dns-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Domains API from Short.io — 18 operation(s) for domains.
  name: Short.io Domains API
  phrasing_intents:
  - id: listDomain
    intent: List my short domains
    question: Which short domains do I own?
  - id: getDomain
    intent: Get a short domain's details
    question: What are the details of one short domain?
  - id: createSetting
    intent: Update a short domain's settings
    question: How do I turn on cloaking for all links on a domain?
  - id: createLinkSignatureKey
    intent: Rotate a domain's HMAC link-signature key
    question: How do I rotate the HMAC secret used to sign redirect URLs for a domain?
  - id: deleteLinkSignatureKey
    intent: Clear a domain's HMAC link-signature key
    question: How do I stop redirect URL signing for a domain?
  - id: createTransfer
    intent: Transfer a domain to another organization
    question: How do I transfer a short domain to another organization?
  - id: updateFavicon
    intent: Upload a favicon for a short domain
    question: How do I upload a custom favicon for a short domain?
  - id: deleteFavicon
    intent: Delete a short domain's favicon
    question: How do I remove the favicon from a short domain?
  phrasing_ops: 30
  slug: short-io-domains-api
- baseURL: https://api.short.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Link Bundles API from Short.io — 7 operation(s) for link bundles.
  name: Short.io Link Bundles API
  phrasing_intents:
  - id: listTemplate
    intent: List link bundle templates
    question: Which link bundle templates can I choose from?
  - id: getBundle
    intent: Get a link bundle
    question: How do I see the details of one link bundle?
  - id: updateBundle
    intent: Update a link bundle
    question: Can I change the social links or branding on a bundle?
  - id: deleteBundle
    intent: Delete a link bundle
    question: How do I delete a link bundle?
  - id: createPhoto
    intent: Upload a logo image to a bundle
    question: How do I upload a logo image for a link bundle?
  - id: updateBackgroundImage
    intent: Upload a background image to a bundle
    question: Can I change the background image on a link bundle?
  - id: createBundle
    intent: Create a link bundle
    question: How do I create a new link bundle with social links?
  - id: listLink
    intent: List the links in a bundle
    question: What links are in a link bundle?
  phrasing_ops: 11
  slug: short-io-link-bundles-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Link Duplication API from Short.io — 1 operation(s) for link duplication.
  name: Short.io Link Duplication API
  phrasing_intents:
  - id: createDuplicate
    intent: Duplicate a link with its rules
    question: How do I copy a link and its targeting rules to a new path?
  phrasing_ops: 1
  slug: short-io-link-duplication-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Link Management API from Short.io — 25 operation(s) for link management.
  name: Short.io Link Management API
  phrasing_intents:
  - id: updateOpengraph
    intent: Set a link's Open Graph image
    question: How do I change the Open Graph image shown when a link is shared on social media?
  - id: getPermission
    intent: Check who has access to a link
    question: Who is allowed to edit a particular link?
  - id: createPermission
    intent: Share a link with a user
    question: How do I let a teammate edit a link?
  - id: deletePermission
    intent: Revoke a user's access to a link
    question: How do I stop a teammate from editing a link?
  - id: createQr
    intent: Generate a QR code for a link
    question: How do I get a scannable QR code for a link?
  - id: createHosted
    intent: Generate a hosted QR code for a link
    question: How do I generate a QR code for a link that lives on my Short.io domain?
  - id: listHosted
    intent: List hosted QR codes
    question: Which hosted QR codes have been generated for my links?
  - id: deleteHosted
    intent: Revoke a hosted QR code
    question: How do I delete a hosted QR code I generated?
  phrasing_ops: 27
  slug: short-io-link-management-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Link queries API from Short.io — 11 operation(s) for link queries.
  name: Short.io Link queries API
  phrasing_intents:
  - id: createDebug
    intent: Inspect OpenGraph tags for a URL
    question: How do I fetch the OpenGraph tags for a link protected by hCaptcha?
  - id: getOpengraph
    intent: Get a link's OpenGraph properties
    question: What OpenGraph title and image does a link show?
  - id: postLinksDeeplinksDebug
    intent: Inspect deep link configuration for a URL
    question: How do I verify the deep link configuration for a URL?
  - id: listLink
    intent: List links in a domain
    question: Which links exist in my domain?
  - id: getLink
    intent: Get a link's info by ID
    question: What destination and settings does a short link have?
  - id: expandLink
    intent: Resolve a short link path to its destination
    question: Where does a short link point to?
  - id: listByOriginalUrl
    intent: Look up a link by its original URL
    question: How do I find the short link for an original URL?
  - id: listMultipleByUrl
    intent: Find all links pointing to the same URL
    question: Can I find every short link that points to one destination?
  phrasing_ops: 11
  slug: short-io-link-queries-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Link Targeting API from Short.io — 7 operation(s) for link targeting.
  name: Short.io Link Targeting API
  phrasing_intents:
  - id: getLinkCountry
    intent: Get a link's country targeting
    question: Which countries have different destinations set on a link?
  - id: createLinkCountry
    intent: Target a country on a link
    question: How do I send visitors from a specific country to a different destination?
  - id: createBulk
    intent: Set many countries on a link at once
    question: Can I bulk set several countries on a link in one request?
  - id: deleteLinkCountry
    intent: Remove a country from a link
    question: How do I stop targeting a single country on a link?
  - id: getLinkRegion
    intent: Get a link's region targeting
    question: Which regions have different destinations set on a link?
  - id: createLinkRegion
    intent: Target a link region
    question: How do I send visitors from a particular country to a specific destination?
  - id: getList
    intent: List regions for a country
    question: What regions are set for a given country?
  - id: postLinkRegionBulkByLinkId
    intent: Set many regions on a link at once
    question: Can I bulk set several regions on a link in one request?
  phrasing_ops: 9
  slug: short-io-link-targeting-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Organizations API from Short.io — 1 operation(s) for organizations.
  name: Short.io Organizations API
  phrasing_intents:
  - id: listPlaninfo
    intent: Get an organization's plan and usage
    question: Which plan tier is my organization on and how much of it have we used?
  phrasing_ops: 1
  slug: short-io-organizations-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The Posts API from Short.io — 3 operation(s) for posts.
  name: Short.io Posts API
  phrasing_intents:
  - id: createPost
    intent: Create a content page at a short link
    question: How do I publish a blog post rendered at a short link?
  - id: getPost
    intent: Get a short link post
    question: What does a short link post contain?
  - id: updatePost
    intent: Update a short link post
    question: How do I edit the body of a content page?
  - id: deletePost
    intent: Delete a short link post
    question: How do I remove a content page from a short link?
  - id: createCover
    intent: Upload a cover image for a post
    question: How do I add a cover image to a short link post?
  phrasing_ops: 5
  slug: short-io-posts-api
- baseURL: https://api.short.io
  baseurl_source: declared
  description: The QR Codes API from Short.io — 4 operation(s) for qr codes.
  name: Short.io QR Codes API
  phrasing_intents:
  - id: getSetting
    intent: Get a link's QR code settings
    question: What logo and color are saved on a link's QR code?
  - id: createSetting
    intent: Set a link's QR code settings
    question: How do I put a logo on a link's QR code?
  - id: deleteSetting
    intent: Reset a link's QR code settings to defaults
    question: How do I clear the QR code settings on a link?
  - id: updateLogo
    intent: Upload a logo for a link's QR code
    question: How do I put a brand logo inside a link's QR code?
  - id: getQrcodesetting
    intent: Get a domain's default QR code settings
    question: What default QR code settings apply to every link on a domain?
  - id: createQrcodesetting
    intent: Set a domain's default QR code settings
    question: How do I set a default QR code color for all links on a domain?
  - id: deleteQrcodesetting
    intent: Reset a domain's QR code settings to defaults
    question: How do I clear the default QR code settings on a domain?
  - id: putDomainsQrCodeSettingsLogoByDomainId
    intent: Upload a logo for a domain's QR codes
    question: Can I add a logo to all the QR codes created on my link domain?
  phrasing_ops: 8
  slug: short-io-qr-codes-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/short-io/agentic-access/short-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/short-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/short-io/plans/short-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/short-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/short-io/rules/short-io-rules.yml
  title: ''
  type: Spectral
  url: rules/short-io-rules.yml
- group: design
  href: https://artifacts.apis.io/short-io/vocabulary/short-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/short-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/short-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/short-io/changelog/short-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/short-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.short.io/
- group: auth
  href: https://artifacts.apis.io/short-io/security/short-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/short-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/short-io/errors/short-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/short-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/short-io/conformance/short-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/short-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/short-io/llms/short-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/short-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/short-io/well-known/short-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/short-io-security.txt
- group: agent
  href: https://artifacts.apis.io/short-io/well-known/short-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/short-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/short-io/hosts/short-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/short-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/short-io/vendors/short-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/short-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/short-io/packages/short-io-packages.yml
  title: ''
  type: SDKs
  url: packages/short-io-packages.yml
- group: build
  href: https://artifacts.apis.io/short-io/packages/short-io-packages.yml
  title: ''
  type: Packages
  url: packages/short-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://short.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://short.io/privacy
- group: start
  title: ''
  type: Login
  url: https://app.short.io/public/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.short.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.short.io/changelog
- group: auth
  href: https://artifacts.apis.io/short-io/authentication/short-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/short-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/short-io/security/short-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/short-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/short-io/security/short-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/short-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/short-io/security/short-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/short-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://short.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.short.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.short.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.short.io/category/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://short.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.short.io
- group: commercial
  href: https://artifacts.apis.io/short-io/terms/short-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/short-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/short-io/privacy/short-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/short-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/short-io/compliance/short-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/short-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/short-io/eligibility/short-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/short-io-eligibility.yml
created: '2026-10-26'
description: Short.io provides a URL shortening platform with custom domains, detailed analytics, QR code generation, and deep link debugging. It serves businesses and developers with integrations, enterprise features, and a robust API for creating, managing, and tracking short links across multiple domains and campaigns.
finops:
- has_sources: true
  method: derived
  name: Short.io Finops
  primary_unit: subscription
  service_category: ''
  slug: short-io-finops
  template: false
image: https://short.io/images/og-image-default.png
layout: provider
modified: '2026-10-26'
name: Short.io
nav: Providers
network: true
overview: 'Short.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Audit API, Domain DNS API, Domains API, and 8 more. Tagged areas include URL Shortening, Analytics, QR Codes, Enterprise, and Integration.


  The Short.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Short.io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: Short.io Plans Pricing
  plan_count: 5
  slug: short-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Short.io API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 3
  slug: short-io-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.27
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 55.1
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/short-io/short-io-2026-11-03T143144.png
security:
- kind: authentication
  name: Short.io Authentication
  slug: short-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Short.io Domain Security
  slug: short-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Short.io Vulnerability Disclosure
  slug: short-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Short.io Trust Center
  slug: short-io-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: short-io-create-bundle-with-links
  slug: short-io-create-bundle-with-links
  url: https://artifacts.apis.io/short-io/skills/short-io-create-bundle-with-links.md
- name: short-io-create-link-and-qr
  slug: short-io-create-link-and-qr
  url: https://artifacts.apis.io/short-io/skills/short-io-create-link-and-qr.md
- name: short-io-link-targeting-setup
  slug: short-io-link-targeting-setup
  url: https://artifacts.apis.io/short-io/skills/short-io-link-targeting-setup.md
- name: short-io-qr-code-link-management
  slug: short-io-qr-code-link-management
  url: https://artifacts.apis.io/short-io/skills/short-io-qr-code-link-management.md
slug: short-io
tags:
- URL Shortening
- Analytics
- QR Codes
- Enterprise
- Integration
website: https://short.io/
---
