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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 89
  human_in_the_loop: 0
  name: Webflow API and Documentation Agentic Access
  operation_count: 153
  slug: webflow-api-and-documentation-webflow-agentic-access
  summary_line: 153 operations · 89 acting
api_count: 5
apis:
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Asset Folders API from Webflow API and Documentation — 2 operation(s) for asset folders.
  name: Webflow API and Documentation Asset Folders API
  slug: webflow-api-and-documentation-webflow-asset-folders-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Assets are files that are uploaded to your Webflow account.
  name: Webflow API and Documentation Assets API
  slug: webflow-api-and-documentation-webflow-assets-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Collections are CMS collections of items.
  name: Webflow API and Documentation Collections API
  slug: webflow-api-and-documentation-webflow-collections-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Comments API from Webflow API and Documentation — 3 operation(s) for comments.
  name: Webflow API and Documentation Comments API
  slug: webflow-api-and-documentation-webflow-comments-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Components API from Webflow API and Documentation — 3 operation(s) for components.
  name: Webflow API and Documentation Components API
  slug: webflow-api-and-documentation-webflow-components-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Custom code is JavaScript that is added to your Webflow site.
  name: Webflow API and Documentation Custom Code API
  slug: webflow-api-and-documentation-webflow-custom-code-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Forms are forms that are created on your Webflow site.
  name: Webflow API and Documentation Forms API
  slug: webflow-api-and-documentation-webflow-forms-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Inventory is the stock of e-commerce items in your Webflow site.
  name: Webflow API and Documentation Inventory API
  slug: webflow-api-and-documentation-webflow-inventory-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Items are the individual e-commerce items in your Webflow site.
  name: Webflow API and Documentation Items API
  slug: webflow-api-and-documentation-webflow-items-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Meta is the metadata for your Webflow API token.
  name: Webflow API and Documentation Meta API
  slug: webflow-api-and-documentation-webflow-meta-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Orders are the orders for your Webflow site.
  name: Webflow API and Documentation Orders API
  slug: webflow-api-and-documentation-webflow-orders-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Pages are the pages in your Webflow site.
  name: Webflow API and Documentation Pages API
  slug: webflow-api-and-documentation-webflow-pages-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Products & SKUs are the products and SKUs in your Webflow e-commerce site.
  name: Webflow API and Documentation Products & SKUs API
  slug: webflow-api-and-documentation-webflow-products-skus-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Settings are the e-commerce settings for your Webflow site.
  name: Webflow API and Documentation Settings API
  slug: webflow-api-and-documentation-webflow-settings-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Site Activity API from Webflow API and Documentation — 1 operation(s) for site activity.
  name: Webflow API and Documentation Site Activity API
  slug: webflow-api-and-documentation-webflow-site-activity-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Site Administration API from Webflow API and Documentation — 1 operation(s) for site administration.
  name: Webflow API and Documentation Site Administration API
  slug: webflow-api-and-documentation-webflow-site-administration-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Sites are the sites in your Webflow workspace.
  name: Webflow API and Documentation Sites API
  slug: webflow-api-and-documentation-webflow-sites-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: Webhooks are the webhooks in your Webflow site.
  name: Webflow API and Documentation Webhooks API
  slug: webflow-api-and-documentation-webflow-webhooks-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: spec
  description: The Workspce Audit Logs API from Webflow API and Documentation — 1 operation(s) for workspce audit logs.
  name: Webflow API and Documentation Workspce Audit Logs API
  slug: webflow-api-and-documentation-webflow-workspce-audit-logs-api
arazzos:
- description: List a site's registered scripts, apply one to the site, then publish the site.
  name: Webflow Apply Custom Code and Publish
  slug: webflow-api-and-documentation-webflow-apply-custom-code-workflow
- description: Create a CMS collection on a site, add a custom field, then create and publish a first item.
  name: Webflow Create Collection and First Item
  slug: webflow-api-and-documentation-webflow-create-collection-and-first-item-workflow
- description: Create a draft item, publish the item, then publish the whole site.
  name: Webflow Create Item and Publish Site
  slug: webflow-api-and-documentation-webflow-create-item-and-publish-site-workflow
- description: Create an ecommerce product with its default SKU, confirm it, then publish the site.
  name: Webflow Create Product and Publish
  slug: webflow-api-and-documentation-webflow-create-product-and-publish-workflow
- description: List a site's forms, read the first form's schema, and register a form_submission webhook.
  name: Webflow Form Schema and Submission Webhook
  slug: webflow-api-and-documentation-webflow-form-schema-and-webhook-workflow
- description: List a site's orders, read the first order, and mark it fulfilled.
  name: Webflow Fulfill Order
  slug: webflow-api-and-documentation-webflow-fulfill-order-workflow
- description: Resolve a site, register a webhook for an event, and confirm the registration.
  name: Webflow Register Webhook
  slug: webflow-api-and-documentation-webflow-register-webhook-workflow
- description: List sites, pick a site's first collection, and add an item to it.
  name: Webflow Resolve Site and Add Collection Item
  slug: webflow-api-and-documentation-webflow-resolve-site-add-item-workflow
- description: List a site's pages, read the first page's metadata, update its SEO, then publish the site.
  name: Webflow Update Page SEO and Publish
  slug: webflow-api-and-documentation-webflow-update-page-seo-workflow
artifact_total: 205
collections:
- collection_type: postman
  name: Webflow Collections API
  slug: postman-webflow-collections
- collection_type: postman
  name: Webflow Data API
  slug: postman-webflow-data-api
- collection_type: postman
  name: Webflow CMS Items API
  slug: postman-webflow-items
- collection_type: postman
  name: Webflow Sites API
  slug: postman-webflow-sites
- collection_type: postman
  name: Webflow Webhooks API
  slug: postman-webflow-webhooks
- collection_type: open
  name: Webflow Collections Asset Folders API
  slug: open-webflow-api-and-documentation-webflow-asset-folders-api
- collection_type: open
  name: Webflow Collections Asset Folders Assets API
  slug: open-webflow-api-and-documentation-webflow-assets-api
- collection_type: open
  name: Webflow Asset Folders Collections API
  slug: open-webflow-api-and-documentation-webflow-collections-api
- collection_type: open
  name: Webflow Collections Asset Folders Comments API
  slug: open-webflow-api-and-documentation-webflow-comments-api
- collection_type: open
  name: Webflow Collections Asset Folders Components API
  slug: open-webflow-api-and-documentation-webflow-components-api
- collection_type: open
  name: Webflow Collections Asset Folders Custom Code API
  slug: open-webflow-api-and-documentation-webflow-custom-code-api
- collection_type: open
  name: Webflow Collections Asset Folders Custom Code - Pages API
  slug: open-webflow-api-and-documentation-webflow-custom-code-pages-api
- collection_type: open
  name: Webflow Collections Asset Folders Custom Code - Sites API
  slug: open-webflow-api-and-documentation-webflow-custom-code-sites-api
- collection_type: open
  name: Webflow Collections Asset Folders Forms API
  slug: open-webflow-api-and-documentation-webflow-forms-api
- collection_type: open
  name: Webflow Collections Asset Folders Inventory API
  slug: open-webflow-api-and-documentation-webflow-inventory-api
- collection_type: open
  name: Webflow Collections Asset Folders Items API
  slug: open-webflow-api-and-documentation-webflow-items-api
- collection_type: open
  name: Webflow Collections Asset Folders Meta API
  slug: open-webflow-api-and-documentation-webflow-meta-api
- collection_type: open
  name: Webflow Collections Asset Folders Orders API
  slug: open-webflow-api-and-documentation-webflow-orders-api
- collection_type: open
  name: Webflow Collections Asset Folders Pages API
  slug: open-webflow-api-and-documentation-webflow-pages-api
- collection_type: open
  name: Webflow Collections Asset Folders Products & SKUs API
  slug: open-webflow-api-and-documentation-webflow-products-skus-api
- collection_type: open
  name: Webflow Collections Asset Folders Registered Scripts API
  slug: open-webflow-api-and-documentation-webflow-registered-scripts-api
- collection_type: open
  name: Webflow Collections Asset Folders Settings API
  slug: open-webflow-api-and-documentation-webflow-settings-api
- collection_type: open
  name: Webflow Collections Asset Folders Site Activity API
  slug: open-webflow-api-and-documentation-webflow-site-activity-api
- collection_type: open
  name: Webflow Collections Asset Folders Site Administration API
  slug: open-webflow-api-and-documentation-webflow-site-administration-api
- collection_type: open
  name: Webflow Collections Asset Folders Sites API
  slug: open-webflow-api-and-documentation-webflow-sites-api
- collection_type: open
  name: Webflow Collections Asset Folders Webhooks API
  slug: open-webflow-api-and-documentation-webflow-webhooks-api
- collection_type: open
  name: Webflow Collections Asset Folders Workspce Audit Logs API
  slug: open-webflow-api-and-documentation-webflow-workspce-audit-logs-api
- collection_type: open
  name: Webflow Collections API
  slug: open-webflow-collections
- collection_type: open
  name: Webflow Data API
  slug: open-webflow-data-api
- collection_type: open
  name: Webflow CMS Items API
  slug: open-webflow-items
- collection_type: open
  name: Webflow Sites API
  slug: open-webflow-sites
- collection_type: open
  name: Webflow Webhooks API
  slug: open-webflow-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/plans/webflow-api-and-documentation-webflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webflow-api-and-documentation-webflow-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/finops/webflow-api-and-documentation-webflow-finops.yml
  title: ''
  type: FinOps
  url: finops/webflow-api-and-documentation-webflow-finops.yml
- group: other
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/capabilities/webflow-api-and-documentation-webflow-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/webflow-api-and-documentation-webflow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/agentic-access/webflow-api-and-documentation-webflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webflow-api-and-documentation-webflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/security/webflow-api-and-documentation-webflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webflow-api-and-documentation-webflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/security/webflow-api-and-documentation-webflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webflow-api-and-documentation-webflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/security/webflow-api-and-documentation-webflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webflow-api-and-documentation-webflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/authentication/webflow-api-and-documentation-webflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webflow-api-and-documentation-webflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/scopes/webflow-api-and-documentation-webflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webflow-api-and-documentation-webflow-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/webflow-api-and-documentation/overview
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-apply-custom-code-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-apply-custom-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-create-collection-and-first-item-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-create-collection-and-first-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-create-item-and-publish-site-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-create-item-and-publish-site-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-create-product-and-publish-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-create-product-and-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-form-schema-and-webhook-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-form-schema-and-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-fulfill-order-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-fulfill-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-register-webhook-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-register-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-resolve-site-add-item-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-resolve-site-add-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/arazzo/webflow-api-and-documentation-webflow-update-page-seo-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/webflow-api-and-documentation-webflow-update-page-seo-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webflow-inc-
- group: start
  title: ''
  type: Portal
  url: https://developers.webflow.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.webflow.com/data/reference/rest-introduction/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://developers.webflow.com/data/reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.webflow.com/data/reference/rate-limits
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.webflow.com/data/v2.0.0/changelog
- group: build
  title: ''
  type: SDKs
  url: https://developers.webflow.com/data/reference/sdks
- group: company
  title: ''
  type: Website
  url: https://webflow.com/
- group: company
  title: ''
  type: Blog
  url: https://webflow.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.webflow.com/
- group: operate
  title: ''
  type: Community
  url: https://forum.webflow.com/
- group: learn
  title: ''
  type: Academy
  url: https://university.webflow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webflow
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webflow.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webflow.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webflow.com/
- group: other
  title: ''
  type: Marketplace
  url: https://webflow.com/marketplace
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/rules/webflow-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/webflow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/vocabulary/webflow-api-and-documentation-webflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webflow-api-and-documentation-webflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/json-ld/webflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webflow-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://webflow.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/terms/webflow-api-and-documentation-webflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webflow-api-and-documentation-webflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/privacy/webflow-api-and-documentation-webflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webflow-api-and-documentation-webflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/eligibility/webflow-api-and-documentation-webflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webflow-api-and-documentation-webflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webflow-api-and-documentation-webflow/data-license/webflow-api-and-documentation-webflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webflow-api-and-documentation-webflow-data-license.yml
created: '2026-03-16'
description: Webflow provides a visual web development platform with a comprehensive REST API for programmatically managing sites, CMS collections, ecommerce, assets, users, and forms. The Webflow Data API v2 enables developers to build integrations, automate content workflows, and extend Webflow's core functionality. All V2 API endpoints start with https://api.webflow.com/v2 and support OAuth 2.0 and API key authentication.
examples:
- key_count: 6
  name: Webflow API and Documentation Add Custom Code To Page Example
  slug: webflow-api-and-documentation-webflow-add-custom-code-to-page-example
- key_count: 6
  name: Webflow API and Documentation Add Custom Code Tosite Example
  slug: webflow-api-and-documentation-webflow-add-custom-code-tosite-example
- key_count: 6
  name: Webflow API and Documentation Authorized By Example
  slug: webflow-api-and-documentation-webflow-authorized-by-example
- key_count: 6
  name: Webflow API and Documentation Collection Details Example
  slug: webflow-api-and-documentation-webflow-collection-details-example
- key_count: 6
  name: Webflow API and Documentation Create Asset Example
  slug: webflow-api-and-documentation-webflow-create-asset-example
- key_count: 6
  name: Webflow API and Documentation Create Asset Folder Example
  slug: webflow-api-and-documentation-webflow-create-asset-folder-example
- key_count: 6
  name: Webflow API and Documentation Create Collection Example
  slug: webflow-api-and-documentation-webflow-create-collection-example
- key_count: 6
  name: Webflow API and Documentation Create Field Example
  slug: webflow-api-and-documentation-webflow-create-field-example
- key_count: 6
  name: Webflow API and Documentation Create Item Example
  slug: webflow-api-and-documentation-webflow-create-item-example
- key_count: 6
  name: Webflow API and Documentation Create Item Live Example
  slug: webflow-api-and-documentation-webflow-create-item-live-example
- key_count: 6
  name: Webflow API and Documentation Create Items Example
  slug: webflow-api-and-documentation-webflow-create-items-example
- key_count: 6
  name: Webflow API and Documentation Create Product Example
  slug: webflow-api-and-documentation-webflow-create-product-example
- key_count: 6
  name: Webflow API and Documentation Create Redirect Example
  slug: webflow-api-and-documentation-webflow-create-redirect-example
- key_count: 6
  name: Webflow API and Documentation Create Site Example
  slug: webflow-api-and-documentation-webflow-create-site-example
- key_count: 6
  name: Webflow API and Documentation Create Skus Example
  slug: webflow-api-and-documentation-webflow-create-skus-example
- key_count: 6
  name: Webflow API and Documentation Create Webhook Example
  slug: webflow-api-and-documentation-webflow-create-webhook-example
- key_count: 6
  name: Webflow API and Documentation Delete Asset Example
  slug: webflow-api-and-documentation-webflow-delete-asset-example
- key_count: 6
  name: Webflow API and Documentation Delete Collection Example
  slug: webflow-api-and-documentation-webflow-delete-collection-example
- key_count: 6
  name: Webflow API and Documentation Delete Field Example
  slug: webflow-api-and-documentation-webflow-delete-field-example
- key_count: 6
  name: Webflow API and Documentation Delete Form Submission By Site Example
  slug: webflow-api-and-documentation-webflow-delete-form-submission-by-site-example
- key_count: 6
  name: Webflow API and Documentation Delete Form Submission Example
  slug: webflow-api-and-documentation-webflow-delete-form-submission-example
- key_count: 6
  name: Webflow API and Documentation Delete Item Example
  slug: webflow-api-and-documentation-webflow-delete-item-example
- key_count: 6
  name: Webflow API and Documentation Delete Item Live Example
  slug: webflow-api-and-documentation-webflow-delete-item-live-example
- key_count: 6
  name: Webflow API and Documentation Delete Items Example
  slug: webflow-api-and-documentation-webflow-delete-items-example
- key_count: 6
  name: Webflow API and Documentation Delete Items Live Example
  slug: webflow-api-and-documentation-webflow-delete-items-live-example
- key_count: 6
  name: Webflow API and Documentation Delete Page Custom Code Example
  slug: webflow-api-and-documentation-webflow-delete-page-custom-code-example
- key_count: 6
  name: Webflow API and Documentation Delete Redirects Example
  slug: webflow-api-and-documentation-webflow-delete-redirects-example
- key_count: 6
  name: Webflow API and Documentation Delete Robots Txt Example
  slug: webflow-api-and-documentation-webflow-delete-robots-txt-example
- key_count: 6
  name: Webflow API and Documentation Delete Site Custom Code Example
  slug: webflow-api-and-documentation-webflow-delete-site-custom-code-example
- key_count: 6
  name: Webflow API and Documentation Delete Site Example
  slug: webflow-api-and-documentation-webflow-delete-site-example
- key_count: 6
  name: Webflow API and Documentation Delete Well Known Example
  slug: webflow-api-and-documentation-webflow-delete-well-known-example
- key_count: 6
  name: Webflow API and Documentation Ecommerce Settings Example
  slug: webflow-api-and-documentation-webflow-ecommerce-settings-example
- key_count: 6
  name: Webflow API and Documentation Fulfill Order Example
  slug: webflow-api-and-documentation-webflow-fulfill-order-example
- key_count: 6
  name: Webflow API and Documentation Get Asset Example
  slug: webflow-api-and-documentation-webflow-get-asset-example
- key_count: 6
  name: Webflow API and Documentation Get Asset Folder Example
  slug: webflow-api-and-documentation-webflow-get-asset-folder-example
- key_count: 6
  name: Webflow API and Documentation Get Comment Thread Example
  slug: webflow-api-and-documentation-webflow-get-comment-thread-example
- key_count: 6
  name: Webflow API and Documentation Get Component Content Example
  slug: webflow-api-and-documentation-webflow-get-component-content-example
- key_count: 6
  name: Webflow API and Documentation Get Component Properties Example
  slug: webflow-api-and-documentation-webflow-get-component-properties-example
- key_count: 6
  name: Webflow API and Documentation Get Custom Domains Example
  slug: webflow-api-and-documentation-webflow-get-custom-domains-example
- key_count: 6
  name: Webflow API and Documentation Get Form Schema Example
  slug: webflow-api-and-documentation-webflow-get-form-schema-example
- key_count: 6
  name: Webflow API and Documentation Get Form Submission By Site Example
  slug: webflow-api-and-documentation-webflow-get-form-submission-by-site-example
- key_count: 6
  name: Webflow API and Documentation Get Form Submission Example
  slug: webflow-api-and-documentation-webflow-get-form-submission-example
- key_count: 6
  name: Webflow API and Documentation Get Item Example
  slug: webflow-api-and-documentation-webflow-get-item-example
- key_count: 6
  name: Webflow API and Documentation Get Item Live Example
  slug: webflow-api-and-documentation-webflow-get-item-live-example
- key_count: 6
  name: Webflow API and Documentation Get Order Example
  slug: webflow-api-and-documentation-webflow-get-order-example
- key_count: 6
  name: Webflow API and Documentation Get Page Custom Code Example
  slug: webflow-api-and-documentation-webflow-get-page-custom-code-example
- key_count: 6
  name: Webflow API and Documentation Get Page Metadata Example
  slug: webflow-api-and-documentation-webflow-get-page-metadata-example
- key_count: 6
  name: Webflow API and Documentation Get Product Example
  slug: webflow-api-and-documentation-webflow-get-product-example
- key_count: 6
  name: Webflow API and Documentation Get Redirects Example
  slug: webflow-api-and-documentation-webflow-get-redirects-example
- key_count: 6
  name: Webflow API and Documentation Get Robots Txt Example
  slug: webflow-api-and-documentation-webflow-get-robots-txt-example
- key_count: 6
  name: Webflow API and Documentation Get Scripts Example
  slug: webflow-api-and-documentation-webflow-get-scripts-example
- key_count: 6
  name: Webflow API and Documentation Get Site Activity Logs Example
  slug: webflow-api-and-documentation-webflow-get-site-activity-logs-example
- key_count: 6
  name: Webflow API and Documentation Get Site Custom Code Blocks Example
  slug: webflow-api-and-documentation-webflow-get-site-custom-code-blocks-example
- key_count: 6
  name: Webflow API and Documentation Get Site Custom Code Example
  slug: webflow-api-and-documentation-webflow-get-site-custom-code-example
- key_count: 6
  name: Webflow API and Documentation Get Site Example
  slug: webflow-api-and-documentation-webflow-get-site-example
- key_count: 6
  name: Webflow API and Documentation Get Site Plan Example
  slug: webflow-api-and-documentation-webflow-get-site-plan-example
- key_count: 6
  name: Webflow API and Documentation Get Static Content Example
  slug: webflow-api-and-documentation-webflow-get-static-content-example
- key_count: 6
  name: Webflow API and Documentation Get Webhook Example
  slug: webflow-api-and-documentation-webflow-get-webhook-example
- key_count: 6
  name: Webflow API and Documentation Get Workspace Audit Logs Example
  slug: webflow-api-and-documentation-webflow-get-workspace-audit-logs-example
- key_count: 6
  name: Webflow API and Documentation Introspect Example
  slug: webflow-api-and-documentation-webflow-introspect-example
- key_count: 6
  name: Webflow API and Documentation List Asset Folders Example
  slug: webflow-api-and-documentation-webflow-list-asset-folders-example
- key_count: 6
  name: Webflow API and Documentation List Assets Example
  slug: webflow-api-and-documentation-webflow-list-assets-example
- key_count: 6
  name: Webflow API and Documentation List Collection Items Example
  slug: webflow-api-and-documentation-webflow-list-collection-items-example
- key_count: 6
  name: Webflow API and Documentation List Collection Items Live Example
  slug: webflow-api-and-documentation-webflow-list-collection-items-live-example
- key_count: 6
  name: Webflow API and Documentation List Collections Example
  slug: webflow-api-and-documentation-webflow-list-collections-example
- key_count: 6
  name: Webflow API and Documentation List Comment Replies Example
  slug: webflow-api-and-documentation-webflow-list-comment-replies-example
- key_count: 6
  name: Webflow API and Documentation List Comment Threads Example
  slug: webflow-api-and-documentation-webflow-list-comment-threads-example
- key_count: 6
  name: Webflow API and Documentation List Components Example
  slug: webflow-api-and-documentation-webflow-list-components-example
- key_count: 6
  name: Webflow API and Documentation List Forms Example
  slug: webflow-api-and-documentation-webflow-list-forms-example
- key_count: 6
  name: Webflow API and Documentation List Inventory Example
  slug: webflow-api-and-documentation-webflow-list-inventory-example
- key_count: 6
  name: Webflow API and Documentation List Orders Example
  slug: webflow-api-and-documentation-webflow-list-orders-example
- key_count: 6
  name: Webflow API and Documentation List Pages Example
  slug: webflow-api-and-documentation-webflow-list-pages-example
- key_count: 6
  name: Webflow API and Documentation List Products Example
  slug: webflow-api-and-documentation-webflow-list-products-example
- key_count: 6
  name: Webflow API and Documentation List Sites Example
  slug: webflow-api-and-documentation-webflow-list-sites-example
- key_count: 6
  name: Webflow API and Documentation List Submissions By Site Example
  slug: webflow-api-and-documentation-webflow-list-submissions-by-site-example
- key_count: 6
  name: Webflow API and Documentation List Submissions Example
  slug: webflow-api-and-documentation-webflow-list-submissions-example
- key_count: 6
  name: Webflow API and Documentation List Webhooks Example
  slug: webflow-api-and-documentation-webflow-list-webhooks-example
- key_count: 6
  name: Webflow API and Documentation Modify Form Submission By Site Example
  slug: webflow-api-and-documentation-webflow-modify-form-submission-by-site-example
- key_count: 6
  name: Webflow API and Documentation Modify Form Submission Example
  slug: webflow-api-and-documentation-webflow-modify-form-submission-example
- key_count: 6
  name: Webflow API and Documentation Patch Asset Example
  slug: webflow-api-and-documentation-webflow-patch-asset-example
- key_count: 6
  name: Webflow API and Documentation Post Hosted Script Example
  slug: webflow-api-and-documentation-webflow-post-hosted-script-example
- key_count: 6
  name: Webflow API and Documentation Post Inline Scripts Example
  slug: webflow-api-and-documentation-webflow-post-inline-scripts-example
- key_count: 6
  name: Webflow API and Documentation Publish Item Example
  slug: webflow-api-and-documentation-webflow-publish-item-example
- key_count: 6
  name: Webflow API and Documentation Refund Order Example
  slug: webflow-api-and-documentation-webflow-refund-order-example
- key_count: 6
  name: Webflow API and Documentation Remove Webhook Example
  slug: webflow-api-and-documentation-webflow-remove-webhook-example
- key_count: 6
  name: Webflow API and Documentation Replace Robots Txt Example
  slug: webflow-api-and-documentation-webflow-replace-robots-txt-example
- key_count: 6
  name: Webflow API and Documentation Set Well Known Example
  slug: webflow-api-and-documentation-webflow-set-well-known-example
- key_count: 6
  name: Webflow API and Documentation Site Publish Example
  slug: webflow-api-and-documentation-webflow-site-publish-example
- key_count: 6
  name: Webflow API and Documentation Unfulfill Order Example
  slug: webflow-api-and-documentation-webflow-unfulfill-order-example
- key_count: 6
  name: Webflow API and Documentation Update Component Content Example
  slug: webflow-api-and-documentation-webflow-update-component-content-example
- key_count: 6
  name: Webflow API and Documentation Update Component Properties Example
  slug: webflow-api-and-documentation-webflow-update-component-properties-example
- key_count: 6
  name: Webflow API and Documentation Update Field Example
  slug: webflow-api-and-documentation-webflow-update-field-example
- key_count: 6
  name: Webflow API and Documentation Update Inventory Example
  slug: webflow-api-and-documentation-webflow-update-inventory-example
- key_count: 6
  name: Webflow API and Documentation Update Item Example
  slug: webflow-api-and-documentation-webflow-update-item-example
- key_count: 6
  name: Webflow API and Documentation Update Item Live Example
  slug: webflow-api-and-documentation-webflow-update-item-live-example
- key_count: 6
  name: Webflow API and Documentation Update Items Example
  slug: webflow-api-and-documentation-webflow-update-items-example
- key_count: 6
  name: Webflow API and Documentation Update Items Live Example
  slug: webflow-api-and-documentation-webflow-update-items-live-example
- key_count: 6
  name: Webflow API and Documentation Update Order Example
  slug: webflow-api-and-documentation-webflow-update-order-example
- key_count: 6
  name: Webflow API and Documentation Update Page Settings Example
  slug: webflow-api-and-documentation-webflow-update-page-settings-example
- key_count: 6
  name: Webflow API and Documentation Update Product Example
  slug: webflow-api-and-documentation-webflow-update-product-example
- key_count: 6
  name: Webflow API and Documentation Update Redirect Example
  slug: webflow-api-and-documentation-webflow-update-redirect-example
- key_count: 6
  name: Webflow API and Documentation Update Robots Txt Example
  slug: webflow-api-and-documentation-webflow-update-robots-txt-example
- key_count: 6
  name: Webflow API and Documentation Update Site Example
  slug: webflow-api-and-documentation-webflow-update-site-example
- key_count: 6
  name: Webflow API and Documentation Update Sku Example
  slug: webflow-api-and-documentation-webflow-update-sku-example
- key_count: 6
  name: Webflow API and Documentation Update Static Content Example
  slug: webflow-api-and-documentation-webflow-update-static-content-example
- key_count: 7
  name: Webflow Collection Item Example
  slug: webflow-collection-item-example
- key_count: 10
  name: Webflow Order Example
  slug: webflow-order-example
- key_count: 13
  name: Webflow Site Example
  slug: webflow-site-example
- key_count: 7
  name: Webflow Webhook Example
  slug: webflow-webhook-example
features:
- description: Drag-and-drop visual web design with clean, semantic HTML/CSS output.
  name: Visual Web Builder
- description: Programmatic management of CMS collections and items for dynamic content.
  name: CMS API
- description: Full ecommerce API for products, orders, inventory, and payment processing.
  name: Ecommerce API
- description: Secure OAuth 2.0 authorization for building Webflow apps and integrations.
  name: OAuth 2.0
- description: Real-time event notifications for form submissions, publishing, and ecommerce events.
  name: Webhooks
- description: Build custom panels and tools that run inside the Webflow Designer.
  name: Designer Extensions
- description: Programmatically publish Webflow sites to staging or production domains.
  name: Site Publishing API
- description: Manage multiple Webflow sites across workspaces from a single API key.
  name: Multisite Support
finops:
- has_sources: true
  method: generated
  name: Webflow API and Documentation Finops
  primary_unit: ''
  service_category: Web Publishing / CMS
  slug: webflow-api-and-documentation-webflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/webflow-api-and-documentation-webflow.png
json_schemas:
- name: Webflow Collection Item
  property_count: 8
  slug: webflow-collection-item
- name: Webflow Ecommerce Order
  property_count: 32
  slug: webflow-order
- name: Webflow Site
  property_count: 14
  slug: webflow-site
- name: Webflow Webhook
  property_count: 8
  slug: webflow-webhook
json_structures:
- name: Webflow API and Documentation Structure
  property_count: 0
  slug: webflow-api-and-documentation-webflow-structure
- name: Webflow Collection Item Structure
  property_count: 8
  slug: webflow-collection-item-structure
- name: Webflow Order Structure
  property_count: 32
  slug: webflow-order-structure
- name: Webflow Site Structure
  property_count: 14
  slug: webflow-site-structure
- name: Webflow Webhook Structure
  property_count: 8
  slug: webflow-webhook-structure
jsonld:
- class_count: 18
  name: Webflow Context
  property_count: 7
  slug: webflow-context
layout: provider
modified: '2026-05-19'
name: Webflow API and Documentation
nav: Providers
network: true
overview: 'Webflow API and Documentation publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Asset Folders API, Assets API, Collections API, and 16 more. Tagged areas include CMS, Content Management, E-Commerce, No-Code, and Publishing.


  The Webflow API and Documentation catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Webflow API and Documentation''s developer surface includes authentication, developer portal, getting-started guide, changelog, engineering blog, support, academy / training, and 37 more developer resources.'
plans:
- name: Webflow API and Documentation Plans Pricing
  plan_count: 5
  slug: webflow-api-and-documentation-webflow-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Webflow API and Documentation Rate Limits
  slug: webflow-api-and-documentation-webflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Webflow API and Documentation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: webflow-api-and-documentation-webflow-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Webflow API and Documentation API Rules
  rule_count: 12
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 10
  slug: webflow-api-and-documentation-webflow-spectral-rules
- authorship: unmarked
  effective_rule_count: 26
  extends: []
  name: Webflow API and Documentation — webflow rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 8
    warn: 10
  slug: webflow-spectral-rules
scopes:
- name: Webflow API and Documentation Scopes
  scope_count: 29
  slug: webflow-api-and-documentation-webflow-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 31
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 70.9
    developer_ergonomics: 58.3
    discoverability: 69.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/webflow-api-and-documentation-webflow/webflow-api-and-documentation-webflow-2026-06-20T201331.png
security:
- kind: authentication
  name: Webflow API and Documentation Authentication
  slug: webflow-api-and-documentation-webflow-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Webflow API and Documentation Domain Security
  slug: webflow-api-and-documentation-webflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Webflow API and Documentation Vulnerability Disclosure
  slug: webflow-api-and-documentation-webflow-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Webflow API and Documentation Trust Center
  slug: webflow-api-and-documentation-webflow-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR
slug: webflow-api-and-documentation-webflow
tags:
- CMS
- Content Management
- E-Commerce
- No-Code
- Publishing
- Web Development
use_cases:
- description: Use Webflow as a headless CMS, managing content via the API and rendering with any frontend framework.
  name: Headless CMS
- description: Automatically create and publish CMS items from external data sources like spreadsheets or databases.
  name: Content Automation
- description: Sync Webflow product catalog and orders with ERP or inventory management systems.
  name: Ecommerce Integration
- description: Manage content across multiple Webflow sites programmatically from a centralized platform.
  name: Multi-Site Management
- description: Process form submissions via webhooks to integrate with CRM or marketing automation platforms.
  name: Form Lead Processing
- description: Automate Webflow site publishing as part of CI/CD pipelines or content approval workflows.
  name: Site Deployment Automation
website: https://webflow.com/
---
