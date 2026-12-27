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
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Microsoft Edge Agentic Access
  operation_count: 12
  slug: microsoft-edge-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 8
apis:
- description: Build browser extensions for Microsoft Edge using the Chromium-based extensions platform. Supports the WebExtensions API standard for cross-browser compatibility.
  name: Microsoft Edge Extensions API
  slug: edge-extensions-api
- description: Modern web APIs and standards supported in Microsoft Edge, including Progressive Web App capabilities, Web Components, and emerging web platform features.
  name: Microsoft Edge Web Platform APIs
  slug: edge-web-platform-apis
- baseURL: https://api.addons.microsoftedge.microsoft.com
  baseurl_source: declared
  description: Browser-level information and management
  name: Microsoft Edge Browser API
  phrasing_intents:
  - id: getBrowserVersion
    intent: Get the browser version and protocol details
    question: Which browser name, protocol version and user agent does the browser target report?
  - id: getProtocolSchema
    intent: Get the DevTools Protocol schema
    question: Where can I get the full DevTools Protocol schema as JSON?
  phrasing_ops: 2
  slug: microsoft-edge-browser-api
- baseURL: https://api.addons.microsoftedge.microsoft.com
  baseurl_source: declared
  description: Upload and manage extension packages
  name: Microsoft Edge Packages API
  phrasing_intents:
  - id: uploadPackage
    intent: Upload an extension package as a draft
    question: How do I upload a ZIP or CRX file for an extension I'm submitting?
  - id: getPackageUploadStatus
    intent: Check an extension package upload
    question: Has my extension package upload finished?
  phrasing_ops: 2
  slug: microsoft-edge-packages-api
- baseURL: https://api.addons.microsoftedge.microsoft.com
  baseurl_source: declared
  description: Page target management
  name: Microsoft Edge Pages API
  phrasing_intents:
  - id: closeTarget
    intent: Close a target page via the POST endpoint
    question: Is there a POST call to close a target tab or page?
  - id: getJsonCloseByTargetId
    intent: Close a target page via the JSON endpoint
    question: Can I close a DevTools target page through the JSON protocol?
  phrasing_ops: 2
  slug: microsoft-edge-pages-api
- description: Manage extension products in the Edge Add-ons store
  name: Microsoft Edge Products API
  slug: microsoft-edge-products-api
- baseURL: https://api.addons.microsoftedge.microsoft.com
  baseurl_source: declared
  description: Publish and unpublish extensions
  name: Microsoft Edge Publishing API
  phrasing_intents:
  - id: createSubmission
    intent: Submit an extension for review and publication
    question: How do I submit an Edge add-on for review and publication?
  - id: getSubmission
    intent: Check an extension submission's status
    question: Has my submitted extension been approved yet?
  phrasing_ops: 2
  slug: microsoft-edge-publishing-api
- baseURL: https://api.addons.microsoftedge.microsoft.com
  baseurl_source: declared
  description: Discover and manage debuggable browser targets
  name: Microsoft Edge Targets API
  phrasing_intents:
  - id: listTargets
    intent: List debuggable targets
    question: Which pages, service workers and extensions can I debug?
  phrasing_ops: 1
  slug: microsoft-edge-targets-api
arazzos:
- description: List debuggable targets, branch on whether any exist, and close the first target.
  name: Microsoft Edge Find And Close Target
  slug: microsoft-edge-find-and-close-target-workflow
- description: Read the browser version and then fetch the full DevTools Protocol schema.
  name: Microsoft Edge Inspect Browser Environment
  slug: microsoft-edge-inspect-browser-environment-workflow
- description: Upload a new extension package, wait for validation, then create and track a store submission.
  name: Microsoft Edge Publish Extension Update
  slug: microsoft-edge-publish-extension-update-workflow
- description: Create a submission for an already-uploaded draft and poll it until Published or Failed.
  name: Microsoft Edge Submit Draft And Track
  slug: microsoft-edge-submit-draft-and-track-workflow
- description: Upload a draft package for a product and poll until the package is validated.
  name: Microsoft Edge Upload Package And Validate
  slug: microsoft-edge-upload-package-and-validate-workflow
artifact_total: 80
collections:
- collection_type: postman
  name: Microsoft Edge Add-ons API
  slug: postman-microsoft-edge-addons-api
- collection_type: postman
  name: Microsoft Edge DevTools Protocol HTTP API
  slug: postman-microsoft-edge-devtools-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser API
  slug: open-microsoft-edge-browser-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser Packages API
  slug: open-microsoft-edge-packages-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser Pages API
  slug: open-microsoft-edge-pages-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser Products API
  slug: open-microsoft-edge-products-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser Publishing API
  slug: open-microsoft-edge-publishing-api
- collection_type: open
  name: Microsoft Edge Add-ons Browser Targets API
  slug: open-microsoft-edge-targets-api
common:
- group: design
  href: https://artifacts.apis.io/microsoft-edge/rules/microsoft-edge-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-edge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/rules/microsoft-edge-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-edge-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/rules/microsoft-edge-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-edge-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/json-ld/microsoft-edge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-edge-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-edge/vocabulary/microsoft-edge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-edge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/data-model/microsoft-edge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-edge-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/conventions/microsoft-edge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-edge-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/microsoft-edge/extensions/update/api/addons-api-reference
- group: design
  href: https://artifacts.apis.io/microsoft-edge/lifecycle/microsoft-edge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-edge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/errors/microsoft-edge-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-edge-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/errors/microsoft-edge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-edge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/conformance/microsoft-edge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-edge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-edge/llms/microsoft-edge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-edge-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-edge/well-known/microsoft-edge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-edge-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-edge/well-known/microsoft-edge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-edge-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-edge/hosts/microsoft-edge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-edge-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-edge/integrations/microsoft-edge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-edge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-edge/vendors/microsoft-edge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-edge-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-edge/packages/microsoft-edge-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-edge-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-edge/security/microsoft-edge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-edge-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-edge/plans/microsoft-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-edge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-edge/rate-limits/microsoft-edge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-edge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-edge/finops/microsoft-edge-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-edge-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-edge/agentic-access/microsoft-edge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-edge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-edge/security/microsoft-edge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-edge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-edge/security/microsoft-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-edge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-edge/authentication/microsoft-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-edge-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-edge/overview
- group: design
  href: https://artifacts.apis.io/microsoft-edge/arazzo/microsoft-edge-find-and-close-target-workflow.yml
  title: Microsoft Edge Find And Close Target
  type: Arazzo
  url: arazzo/microsoft-edge-find-and-close-target-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/arazzo/microsoft-edge-inspect-browser-environment-workflow.yml
  title: Microsoft Edge Inspect Browser Environment
  type: Arazzo
  url: arazzo/microsoft-edge-inspect-browser-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/arazzo/microsoft-edge-publish-extension-update-workflow.yml
  title: Microsoft Edge Publish Extension Update
  type: Arazzo
  url: arazzo/microsoft-edge-publish-extension-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/arazzo/microsoft-edge-submit-draft-and-track-workflow.yml
  title: Microsoft Edge Upload Package And Validate
  type: Arazzo
  url: arazzo/microsoft-edge-submit-draft-and-track-workflow.yml
- group: docs
  title: Microsoft Edge Documentation
  type: Documentation
  url: https://learn.microsoft.com/en-us/microsoft-edge/
- group: start
  title: Microsoft Edge Developer Portal
  type: DeveloperPortal
  url: https://developer.microsoft.com/microsoft-edge/
- group: company
  title: Microsoft Edge Blog
  type: Blog
  url: https://blogs.windows.com/msedgedev/
- group: build
  title: MicrosoftEdge GitHub Organization
  type: GitHubOrganization
  url: https://github.com/MicrosoftEdge
- group: build
  title: WebView2 Samples Repository
  type: GitHubRepository
  url: https://github.com/MicrosoftEdge/WebView2Samples
- group: operate
  title: Microsoft Edge DevTools Documentation
  type: Support
  url: https://learn.microsoft.com/en-us/microsoft-edge/devtools-guide-chromium/
- group: operate
  title: Microsoft Edge Release Notes
  type: ReleaseNotes
  url: https://learn.microsoft.com/en-us/microsoft-edge/web-platform/release-notes/
- group: operate
  title: Microsoft Edge Platform Status
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnote-stable-channel
- group: other
  title: Microsoft Edge Dev on X
  type: X
  url: https://twitter.com/MSEdgeDev
- group: commercial
  title: Microsoft Terms of Use
  type: TermsOfService
  url: https://www.microsoft.com/legal/terms-of-use
- group: commercial
  title: Microsoft Privacy Statement
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/privacystatement
- group: build
  title: WebView2 SDK (NuGet)
  type: SDKs
  url: https://www.nuget.org/packages/Microsoft.Web.WebView2
- group: start
  title: Microsoft Edge Partner Center
  type: Signup
  url: https://partner.microsoft.com/dashboard/microsoftedge/
- group: start
  title: Microsoft Partner Center Login
  type: Login
  url: https://partner.microsoft.com/dashboard/
- group: other
  title: Microsoft Edge Add-ons Store
  type: Marketplace
  url: https://microsoftedge.microsoft.com/addons/
- group: design
  href: https://artifacts.apis.io/microsoft-edge/json-ld/microsoft-edge-devtools-api-context.jsonld
  title: DevTools API Context
  type: JSONLD
  url: json-ld/microsoft-edge-devtools-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-edge/json-ld/microsoft-edge-addons-api-context.jsonld
  title: Add-ons API Context
  type: JSONLD
  url: json-ld/microsoft-edge-addons-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-edge/rules/microsoft-edge-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-edge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-edge/vocabulary/microsoft-edge-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-edge-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/microsoft-edge/terms/microsoft-edge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-edge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-edge/privacy/microsoft-edge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-edge-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-edge/deprecation/microsoft-edge-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-edge-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-edge/compliance/microsoft-edge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-edge-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-edge/eligibility/microsoft-edge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-edge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-edge/ai-preferences/microsoft-edge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-edge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-edge/data-license/microsoft-edge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-edge-data-license.yml
created: '2024-01-01'
description: APIs and resources for Microsoft Edge browser development and integration, including the Edge Add-ons API for extension management, DevTools Protocol for browser debugging and automation, Extensions API for building browser extensions, and Web Platform APIs for progressive web app development.
examples:
- key_count: 3
  name: Addons Api Package Upload Result Example
  slug: addons-api-package-upload-result-example
- key_count: 7
  name: Addons Api Product Example
  slug: addons-api-product-example
- key_count: 2
  name: Addons Api Product List Example
  slug: addons-api-product-list-example
- key_count: 5
  name: Addons Api Submission Example
  slug: addons-api-submission-example
- key_count: 6
  name: Devtools Api Browser Version Example
  slug: devtools-api-browser-version-example
- key_count: 2
  name: Devtools Api Protocol Schema Example
  slug: devtools-api-protocol-schema-example
- key_count: 8
  name: Devtools Api Target Example
  slug: devtools-api-target-example
features:
- description: Programmatically publish, update, and manage browser extensions in the Edge Add-ons store via REST API.
  name: Extension Publishing API
- description: Debug and inspect web pages, service workers, and extensions using the Chrome DevTools Protocol over WebSocket.
  name: Remote Debugging Protocol
- description: Embed Microsoft Edge rendering engine in native desktop applications using the WebView2 SDK.
  name: WebView2 Embedding
- description: Build installable PWAs with offline capability, push notifications, and system integration.
  name: Progressive Web App Support
- description: Build extensions using the Chromium WebExtensions API standard for cross-browser portability.
  name: Cross-Browser Extension Compatibility
- description: Automate browser tasks including page navigation, target management, and performance profiling.
  name: Browser Automation
- description: Load and test unpacked extensions locally during development without publishing to the store.
  name: Extension Sideloading
- description: Build extensions using the latest Manifest V3 specification with service workers and declarative APIs.
  name: Manifest V3 Support
finops:
- has_sources: true
  method: generated
  name: Microsoft Edge Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: microsoft-edge-finops
  template: false
image: https://www.microsoft.com/edge/favicon.ico
integrations:
- description: Authenticate to the Edge Add-ons API using Azure AD OAuth 2.0 client credentials flow.
  name: Azure Active Directory
- description: Manage extension listings, submissions, and analytics through the Partner Center dashboard.
  name: Microsoft Partner Center
- description: Debug Edge browser content directly from VS Code using the Edge DevTools extension.
  name: Visual Studio Code
- description: Automate Microsoft Edge browser for testing using Selenium with the Edge WebDriver.
  name: Selenium WebDriver
- description: Cross-browser automation framework with first-class support for Microsoft Edge testing.
  name: Playwright
- description: Control headless Microsoft Edge instances programmatically using the Puppeteer Node.js library.
  name: Puppeteer
- description: Automate extension publishing and browser testing in CI/CD workflows using GitHub Actions.
  name: GitHub Actions
- description: Integrate WebView2 into Windows desktop applications built with WinUI 3 and the Windows App SDK.
  name: Windows App SDK
json_schemas:
- name: PackageUploadResult
  property_count: 3
  slug: addons-api-package-upload-result
- name: ProductList
  property_count: 2
  slug: addons-api-product-list
- name: Product
  property_count: 7
  slug: addons-api-product
- name: Submission
  property_count: 5
  slug: addons-api-submission
- name: BrowserVersion
  property_count: 6
  slug: devtools-api-browser-version
- name: ProtocolSchema
  property_count: 2
  slug: devtools-api-protocol-schema
- name: Target
  property_count: 8
  slug: devtools-api-target
json_structures:
- name: Addons Api Package Upload Result Structure
  property_count: 3
  slug: addons-api-package-upload-result-structure
- name: Addons Api Product List Structure
  property_count: 2
  slug: addons-api-product-list-structure
- name: Addons Api Product Structure
  property_count: 7
  slug: addons-api-product-structure
- name: Addons Api Submission Structure
  property_count: 5
  slug: addons-api-submission-structure
- name: Devtools Api Browser Version Structure
  property_count: 6
  slug: devtools-api-browser-version-structure
- name: Devtools Api Protocol Schema Structure
  property_count: 2
  slug: devtools-api-protocol-schema-structure
- name: Devtools Api Target Structure
  property_count: 8
  slug: devtools-api-target-structure
jsonld:
- class_count: 3
  name: Microsoft Edge Addons Api Context
  property_count: 13
  slug: microsoft-edge-addons-api-context
- class_count: 7
  name: Microsoft Edge Context
  property_count: 23
  slug: microsoft-edge-context
- class_count: 3
  name: Microsoft Edge Devtools Api Context
  property_count: 16
  slug: microsoft-edge-devtools-api-context
layout: provider
modified: '2026-05-19'
name: Microsoft Edge
nav: Providers
network: true
overview: 'Microsoft Edge is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Browser API, Packages API, Pages API, and 5 more. Tagged areas include Browser, Chromium, Developer Tools, Edge, and Extensions.


  The Microsoft Edge catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Edge''s developer surface includes getting-started guide, authentication, documentation, engineering blog, support, release notes, changelog, and 56 more developer resources.'
plans:
- name: Microsoft Edge Plans Pricing
  plan_count: 2
  slug: microsoft-edge-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Microsoft Edge Rate Limits
  slug: microsoft-edge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Edge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-edge-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Microsoft Edge API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-edge-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Microsoft Edge API Rules
  rule_count: 32
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 16
  slug: microsoft-edge-spectral-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.71
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.0
    catalog_earned_first_party: 0.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 34.0
    developer_ergonomics: 64.0
    discoverability: 91.1
    operational_transparency: 47.6
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-edge/microsoft-edge-2026-08-07T172849.png
security:
- kind: authentication
  name: Microsoft Edge Authentication
  slug: microsoft-edge-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Microsoft Edge Domain Security
  slug: microsoft-edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Edge Vulnerability Disclosure
  slug: microsoft-edge-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Edge Trust Center
  slug: microsoft-edge-trust-center
  summary_line: GDPR
slug: microsoft-edge
tags:
- Browser
- Chromium
- Developer Tools
- Edge
- Extensions
- Microsoft
- Progressive Web Apps
- Web Development
- Webview
use_cases:
- description: Use the Add-ons API to automate CI/CD pipelines for publishing and updating browser extensions.
  name: Automated Extension Deployment
- description: Leverage DevTools Protocol for automated browser testing, performance auditing, and regression detection.
  name: Browser Testing and QA
- description: Embed Edge rendering in desktop applications for custom browser experiences using WebView2.
  name: Custom Browser Controls
- description: Build enterprise extensions for content filtering, security policy enforcement, and compliance monitoring.
  name: Enterprise Content Filtering
- description: Use DevTools Protocol to programmatically navigate pages and extract structured data.
  name: Web Scraping and Data Extraction
- description: Automate accessibility audits using DevTools Protocol to inspect DOM, ARIA attributes, and contrast ratios.
  name: Accessibility Testing
- description: Collect real-time performance metrics, network traces, and JavaScript profiling data via DevTools Protocol.
  name: Performance Monitoring
- description: Build and distribute PWAs through the Microsoft Store with native-like installation and system integration.
  name: Progressive Web App Distribution
website: https://www.microsoft.com/
---
