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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for managing account-level resources
  name: 10Web Account API
  phrasing_intents:
  - id: getV1AccountWebsites
    intent: List websites in my account
    question: Which websites are in my 10Web account?
  - id: deleteV1AccountWebsitesByWebsiteIdDelete
    intent: Delete a website from my account
    question: How do I permanently delete a website from my account?
  - id: postV1AccountWebsitesByWebsiteIdConvertToLive
    intent: Convert a demo site to live
    question: How do I turn a demo website into a live site?
  phrasing_ops: 3
  slug: 10web-account-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for backup management
  name: 10Web Backup API
  phrasing_intents:
  - id: getV1HostingWebsitesByWebsiteIdBackupList
    intent: List a website's backups
    question: What backups exist for my website?
  - id: postV1HostingWebsitesByWebsiteIdBackupRun
    intent: Run a backup for a website
    question: How do I trigger a backup of my website?
  - id: postV1HostingWebsitesByWebsiteIdBackupByBackupIdRestore
    intent: Restore a website from a backup
    question: How do I restore a website from an older backup?
  phrasing_ops: 3
  slug: 10web-backup-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for website builder and page management
  name: 10Web Builder API
  phrasing_intents:
  - id: getV1BuilderWebsitesByWebsiteIdPages
    intent: List a website's builder pages
    question: Which pages are in my 10Web site?
  - id: postV1BuilderWebsitesByWebsiteIdPagesBlankAdd
    intent: Add a blank page to a website
    question: How do I add a new blank page to my site?
  - id: postV1BuilderWebsitesByWebsiteIdPagesDelete
    intent: Delete pages from a website
    question: Can I delete pages from my builder site?
  - id: postV1BuilderWebsitesByWebsiteIdPagesPublish
    intent: Publish or unpublish website pages
    question: How do I publish builder pages on my site?
  - id: postV1BuilderWebsitesByWebsiteIdPagesFrontSet
    intent: Set a website's front page
    question: How do I make a page the homepage of my site?
  - id: postV1BuilderWebsitesByWebsiteIdBuildSecondaryPage
    intent: Generate a secondary page from a description
    question: Can AI write a new page for my site from a description?
  phrasing_ops: 6
  slug: 10web-builder-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for cache management
  name: 10Web Cache API
  phrasing_intents:
  - id: putV1HostingWebsitesByWebsiteIdCacheEnable
    intent: Enable FastCGI caching on a site
    question: How do I turn on FastCGI caching for a WordPress site?
  - id: putV1HostingWebsitesByWebsiteIdCacheDisable
    intent: Disable FastCGI caching on a site
    question: How do I switch off FastCGI caching for a site?
  - id: deleteV1HostingWebsitesByWebsiteIdCache
    intent: Purge all cache for a site
    question: How do I clear every cached page on a website?
  - id: postV1HostingWebsitesByWebsiteIdObjectCacheToggle
    intent: Toggle object caching on a site
    question: How do I turn object caching on or off for a site?
  - id: postV1HostingWebsitesByWebsiteIdObjectCacheFlush
    intent: Flush object cache for a site
    question: How do I clear only the object cache on a site?
  phrasing_ops: 5
  slug: 10web-cache-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for SSL certificate management
  name: 10Web Certificate API
  phrasing_intents:
  - id: getV1HostingWebsitesByWebsiteIdCertificate
    intent: Get a website's SSL certificate
    question: What SSL certificate is installed on my website?
  - id: postV1HostingWebsitesByWebsiteIdCertificateCustom
    intent: Install a custom SSL certificate
    question: How do I upload my own SSL certificate to a site?
  - id: postV1HostingWebsitesByWebsiteIdCertificateFree
    intent: Get a free Let's Encrypt certificate
    question: Can 10Web issue a free Let's Encrypt certificate for my site?
  - id: deleteV1HostingWebsitesByWebsiteIdCertificateRemove
    intent: Remove a website's SSL certificate
    question: How do I remove the SSL certificate from a site?
  phrasing_ops: 4
  slug: 10web-certificate-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for domain management
  name: 10Web Domain API
  phrasing_intents:
  - id: getV1HostingWebsitesByWebsiteIdDomainName
    intent: Get a website's domain names
    question: Which domain names are attached to my website?
  - id: postV1HostingWebsitesByWebsiteIdDomainName
    intent: Add a domain name to a website
    question: How do I point a custom domain at my website?
  - id: postV1HostingWebsitesByWebsiteIdDomainNameByDomainNameIdDefault
    intent: Set a website's default domain
    question: How do I make one domain the main site address?
  - id: deleteV1HostingWebsitesByWebsiteIdDomainNameByDomainNameIdDelete
    intent: Remove a domain from a website
    question: How do I remove a domain from my website?
  phrasing_ops: 4
  slug: 10web-domain-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for PHP version management
  name: 10Web PHP Management API
  phrasing_intents:
  - id: postV1HostingWebsitesByWebsiteIdPhpVersionSwitch
    intent: Switch a website's PHP version
    question: How do I upgrade a hosted website to a newer PHP version?
  - id: postV1HostingWebsitesByWebsiteIdPhpRestart
    intent: Restart PHP for a website
    question: How do I restart PHP on a hosted website?
  - id: getV1HostingSupportedPhpVersions
    intent: List supported PHP versions
    question: Which PHP versions are supported for hosted websites?
  phrasing_ops: 3
  slug: 10web-php-management-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for AI-powered features
  name: 10Web Section Based AI API
  phrasing_intents:
  - id: postV1AiGenerateSite
    intent: Generate an AI website from a business description
    question: How do I get an AI-generated website built for my business description?
  - id: postV1AiGenerateSiteFromSitemap
    intent: Generate a website from a previously created sitemap
    question: Can I build a website using an outline and styles I already generated?
  - id: postV1AiGenerateSitemap
    intent: Generate a sitemap outline and styles with AI
    question: How do I get AI to draft an outline, styles and secondary pages from a business description?
  - id: postV1HostingAiWebsite
    intent: Create a website with AI-generated content
    question: Can I create a new website and have AI write its content in one call?
  phrasing_ops: 4
  slug: 10web-section-based-ai-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for WordPress Vibe Coding - AI-powered website content generation
  name: 10Web Vibe Coding API
  phrasing_intents:
  - id: postV1HostingWvcWebsite
    intent: Create a website with WVC content generation
    question: How do I create a new WordPress site and generate its content with Vibe Coding in one call?
  - id: postV1HostingWebsitesByWebsiteIdSetWvcPlanData
    intent: Activate the WVC plan on an existing site
    question: How do I make an existing website start with a WVC trial plan?
  - id: getV1HostingResellerWvcPlanDefaults
    intent: Get the default WVC plan settings
    question: What WVC plan defaults are set at the workspace level?
  - id: postV1HostingResellerWvcPlanDefaults
    intent: Set the default WVC plan settings
    question: How do I change the default WVC plan title for all new sites?
  - id: postV1WvcByWebsiteIdCreate
    intent: Generate website content with Vibe Coding
    question: How do I generate React-based website content from an outline?
  - id: getV1WvcWebsitesByWebsiteIdCustomLimitations
    intent: Get a site's WVC usage limits
    question: How many WVC website creations and edits has a site used?
  - id: putV1WvcWebsitesByWebsiteIdCustomLimitations
    intent: Update a site's WVC usage limits
    question: How do I cap how many times a site can create or edit WVC websites?
  - id: postV1WvcWebsitesByWebsiteIdResetUsage
    intent: Reset a site's WVC usage counters
    question: How do I clear the WVC creation and edit counts for a site?
  phrasing_ops: 10
  slug: 10web-vibe-coding-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for website creation and management
  name: 10Web Website API
  phrasing_intents:
  - id: postV1HostingWebsite
    intent: Create a website
    question: How do I spin up a new website with a subdomain and admin password?
  - id: getV1HostingWebsitesByWebsiteIdUserInfo
    intent: Get a website's admin user info
    question: What admin username and password were set for my website?
  - id: getV1HostingWebsitesByWebsiteIdInstanceInfo
    intent: Get a website's instance info
    question: Which server instance is my website running on?
  - id: postV1HostingWebsitesByWebsiteIdStagingEnable
    intent: Enable staging for a website
    question: How do I turn on staging for a website so I can test changes?
  - id: postV1HostingWebsitesByStagingWebsiteIdStagingDisable
    intent: Disable staging for a website
    question: How do I turn off staging for a website?
  - id: postV1HostingWebsitesByStagingWebsiteIdPushToLive
    intent: Push staging changes to live
    question: How do I push changes from staging to the live website?
  - id: postV1HostingWebsitesByWebsiteIdPushToStaging
    intent: Push live changes to staging
    question: How do I send changes from the live site to staging for testing?
  - id: postV1HostingWebsitesByWebsiteIdEnable
    intent: Enable a website
    question: How do I make a disabled website live again?
  phrasing_ops: 18
  slug: 10web-website-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for secure WordPress admin panel autologin functionality
  name: 10Web WP Autologin API
  phrasing_intents:
  - id: getV1AccountWebsitesByWebsiteIdSingle?adminUrl={wpAdminUrl}
    intent: Get a one-time login link for a site's admin
    question: Can I log in to a WordPress admin dashboard without a password?
  phrasing_ops: 1
  slug: 10web-wp-autologin-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for DNS zone management
  name: 10Web Zone API
  phrasing_intents:
  - id: getV1HostingZone
    intent: List DNS zones
    question: Which DNS zones does my account have?
  - id: getV1HostingZoneAvailable
    intent: List available DNS zones
    question: Which DNS zones are currently available for new hosting?
  - id: getV1HostingZoneByZoneIdRecords
    intent: List DNS records for a zone
    question: What DNS records are in a particular zone?
  - id: postV1HostingZoneByZoneIdRecordsCreate
    intent: Create a DNS record in a zone
    question: How do I add a new A record to a DNS zone?
  - id: patchV1HostingZoneByZoneIdRecordsByRecordIdUpdate
    intent: Update a DNS record
    question: Can I change the value of an existing DNS record?
  - id: postV1HostingZoneByZoneIdRecordsByRecordId
    intent: Delete a DNS record
    question: How do I remove a DNS record from a zone?
  phrasing_ops: 6
  slug: 10web-zone-api
- baseURL: https://api.10web.io
  baseurl_source: declared
  description: Operations for subdomain management
  name: 10Web Sub Domain API
  phrasing_intents:
  - id: postV1HostingWebsitesSubdomainCheck
    intent: Check whether a subdomain is available
    question: Is a subdomain like shop.my-site.com still available to use?
  - id: postV1HostingWebsitesSubdomainGenerate
    intent: Generate a random available subdomain
    question: Can I get a random subdomain that is still free?
  phrasing_ops: 2
  slug: 10web-sub-domain-api
artifact_total: 35
asyncapis:
- description: ''
  name: 10Web Webhooks
  slug: 10web-webhooks
collections:
- collection_type: open
  name: 10Web API V1 Account API
  slug: open-10web-account-api
- collection_type: open
  name: 10Web API V1 Account Backup API
  slug: open-10web-backup-api
- collection_type: open
  name: 10Web API V1 Account Builder API
  slug: open-10web-builder-api
- collection_type: open
  name: 10Web API V1 Account Cache API
  slug: open-10web-cache-api
- collection_type: open
  name: 10Web API V1 Account Certificate API
  slug: open-10web-certificate-api
- collection_type: open
  name: 10Web API V1 Account Domain API
  slug: open-10web-domain-api
- collection_type: open
  name: 10Web API V1 Account PHP Management API
  slug: open-10web-php-management-api
- collection_type: open
  name: 10Web API V1 Account Section Based AI API
  slug: open-10web-section-based-ai-api
- collection_type: open
  name: 10Web API V1 Account Subdomain API
  slug: open-10web-subdomain-api
- collection_type: open
  name: 10Web API V1 Account Vibe Coding API
  slug: open-10web-vibe-coding-api
- collection_type: open
  name: 10Web API V1 Account Website API
  slug: open-10web-website-api
- collection_type: open
  name: 10Web API V1 Account WP Autologin API
  slug: open-10web-wp-autologin-api
- collection_type: open
  name: 10Web API V1 Account Zone API
  slug: open-10web-zone-api
common:
- group: other
  href: https://artifacts.apis.io/10web/capabilities/10web-capability-edges.yml
  title: 10Web Business Capability Map
  type: CapabilityMap
  url: capabilities/10web-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/10web/plans/10web-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/10web-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://10web.io/blog/feed/
- group: agent
  href: https://artifacts.apis.io/10web/mcp/10web-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/10web-mcp.yml
- group: other
  href: https://artifacts.apis.io/10web/overlays/10web-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/10web-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://10web.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.10web.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.10web.io/hc/en-us/articles/27304964365586-Introduction-to-10Web-API
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.10web.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://10web.io/website-builder-api/
- group: start
  title: ''
  type: SignUp
  url: https://my.10web.io/login
- group: operate
  title: ''
  type: Support
  url: https://help.10web.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://10web.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://10web.io/pricing/
- group: operate
  title: ''
  type: Roadmap
  url: https://help.10web.notion.site/10web-ai-builder-public-roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.10web.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://10web.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://10web.io/legal/privacy-policy/
- group: design
  href: https://artifacts.apis.io/10web/asyncapi/10web-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/10web-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/10web/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/10web/llms/10web-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/10web-llms.txt
- group: auth
  href: https://artifacts.apis.io/10web/security/10web-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/10web-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/10web/well-known/10web-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/10web-well-known.yml
- group: design
  href: https://artifacts.apis.io/10web/lifecycle/10web-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/10web-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/10web/terms/10web-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/10web-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/10web/privacy/10web-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/10web-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/10web/eligibility/10web-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/10web-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/10web/ai-preferences/10web-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/10web-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/10web/data-license/10web-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/10web-data-license.yml
created: '2026-07-17'
description: 10Web is an AI-powered website builder platform that generates, hosts, and manages full WordPress websites on managed infrastructure, powering more than two million websites. Its public REST API — the 10Web Website Builder API (V1) — lets SaaS, agency, and hosting platforms embed 10Web's AI website generation, WordPress hosting, domains, DNS, SSL, backups, and staging as a white-label solution. The API exposes 69 operations across websites, AI/Vibe Coding content generation, domains and DNS zones, SSL certificates, backups, cache and PHP management, subdomains, the page builder, and signed webhooks, all authenticated with an x-api-key header against https://api.10web.io. Originally added to the API Evangelist network as a Sierra Ventures portfolio lead, this profile has been enriched from 10Web's public developer surface.
finops:
- has_sources: true
  method: derived
  name: 10Web Finops
  primary_unit: website
  service_category: ''
  slug: 10web-finops
  template: false
image: https://10web.io/wp-content/uploads/2025/03/OG-img4.jpg
layout: provider
modified: '2026-10-06'
name: 10Web
nav: Providers
network: true
overview: '10Web publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Backup API, Builder API, and 10 more. Tagged areas include Company, Artificial Intelligence, Website Builder, WordPress, and Hosting.


  The 10Web catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  10Web''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: 10Web Plans Pricing
  plan_count: 6
  slug: 10web-plans-pricing
- name: 10Web Price Estimates
  plan_count: 0
  slug: 10web-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: 10Web API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: 10web-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.69
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 53.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/10web/10web-2026-07-25T181101.png
security:
- kind: authentication
  name: 10Web Authentication
  slug: 10web-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 10Web Domain Security
  slug: 10web-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: 10web-generate-ai-website
  slug: 10web-generate-ai-website
  url: https://artifacts.apis.io/10web/skills/10web-generate-ai-website.md
- name: 10web-staging-and-backup
  slug: 10web-staging-and-backup
  url: https://artifacts.apis.io/10web/skills/10web-staging-and-backup.md
slug: 10web
tags:
- Company
- Artificial Intelligence
- Website Builder
- WordPress
- Hosting
- Website Generation
- No-Code
website: https://10web.io/
---
